// PRAYCG Cerelog V1 ESP32 / ADS1299-8, external compact montage, US2.
// Derived from Cerelog-ESP-EEG/ESP-EEG V1_special_differential_fw at
// af1a56e0127e71606afdc7e7ddf0ca831715e09c and PRAYCG V1 compact + D1.
// Requires a US2 reader. No Wi-Fi, Bluetooth, EEPROM writes or test modes.
#include <Arduino.h>
#include <SPI.h>
#include <esp_timer.h>
#include <driver/uart.h>

static constexpr char FW[]="CERELOG_V1_EMG3_EOG2_ALS1_1K_US2";
static constexpr uint8_t PIN_CS=5, PIN_SCLK=18, PIN_MISO=19, PIN_MOSI=23;
static constexpr uint8_t PIN_PWDN=13, PIN_RESET=12, PIN_START=14, PIN_READY=27, PIN_LED=17;
static constexpr uint32_t BAUD=460800;
static constexpr uint8_t COMPLETE=0, NO_EDGE=1, TX_SHORT=2, ABORTED=4;
static constexpr uint32_t MAX_SECONDS=86400, NO_EDGE_US=500000;
static_assert(37UL*1000*10 < BAUD, "Insufficient serial bandwidth");
static_assert(MAX_SECONDS*1000000ULL < (1ULL<<40), "Timestamp would wrap");
static_assert(MAX_SECONDS*1000ULL < (1ULL<<32), "Counter would wrap");
SPIClass adc(VSPI);
static portMUX_TYPE edgeLock = portMUX_INITIALIZER_UNLOCKED;
static volatile uint32_t edges=0;
static volatile uint64_t edgeTime=0;
static uint64_t origin=0, lastSeen=0, limitUs=0, preparedAt=0;
static uint32_t lastHandled=0, attempts=0, skipped=0, races=0, invalid=0, worst=0;
static uint32_t token=0, secondsRequested=0;
static uint8_t regs[24]={}, pending[14]={}, used=0;
static bool prepared=false, running=false, finished=false;
static uint16_t crc16(const uint8_t* p, size_t n) {
    uint16_t crc=0xffff;
    for(size_t i=0;i<n;++i) {
        crc^=uint16_t(p[i])<<8;
        for(int j=0;j<8;++j) crc=(crc&0x8000)?uint16_t((crc<<1)^0x1021):uint16_t(crc<<1);
    }
    return crc;
}
static void be(uint8_t* d, uint64_t v, uint8_t n) {
    while(n) { d[--n]=uint8_t(v); v>>=8; }
}
static uint32_t getBE(const uint8_t* p, int n) {
    uint32_t v=0;
    for(int i=0;i<n;++i) v=(v<<8)|p[i];
    return v;
}
static void selectADC(){digitalWrite(PIN_CS,LOW);delayMicroseconds(1);}
static void releaseADC(){delayMicroseconds(2);digitalWrite(PIN_CS,HIGH);delayMicroseconds(5);}
static void cmd(uint8_t val){selectADC();adc.transfer(val);releaseADC();}
static void writeReg(uint8_t reg,uint8_t value) {
    selectADC();adc.transfer(0x40|reg);delayMicroseconds(3);
    adc.transfer(0);delayMicroseconds(3);adc.transfer(value);releaseADC();
}
static void readRegs() {
    selectADC();adc.transfer(0x20);delayMicroseconds(3);
    adc.transfer(23);delayMicroseconds(3);
    for(uint8_t &v:regs) v=adc.transfer(0);
    releaseADC();
}

// Same register settings as the restored external compact image.
// CH1-2 off + short, CH3/4 temporalis, CH5 ALS x1, CH6 frontalis,
// CH7/8 horizontal/vertical EOG. Five biopotential channels at x24.
static constexpr uint8_t target[24]={
    0x3e,0xb4,0xd0,0xe8,0, 0x81,0x81,0x60,0x60,0,0x60,0x60,0x60,
    0,0,0,0,0,0,0,0x0f,0,0,0
};
static bool checkedReg(uint8_t i){return (i>=1 && i<=17)||(i>=21 && i<=23);}
static void configure() {
    cmd(0x11); // SDATAC
    writeReg(3,target[3]);delay(10);
    for(uint8_t i=1;i<24;++i) if(checkedReg(i)) writeReg(i,target[i]);
}
static bool verifyADC() {
    readRegs();
    if(regs[0]!=target[0]) return false;
    for(uint8_t i=1;i<24;++i) if(checkedReg(i)) {
        const uint8_t mask=(i==3)?0xfe:0xff;
        if((regs[i]&mask)!=target[i]) return false;
    }
    return true;
}
static bool emitPacket(uint8_t *b, size_t n) {
    be(b+n-2,crc16(b,n-2),2);
    // The ESP32 Arduino 3.3.12 wrapper always returns the requested size.
    // The sketch is the only writer. Check acceptance by the UART0 driver.
    return uart_write_bytes(UART_NUM_0,b,n)==int(n);
}
static bool reportConfig() {
    uint8_t b[37+sizeof(FW)-1+2]={'C','M','R',2};
    be(b+4,secondsRequested,4); be(b+8,token,4); b[12]=prepared;
    memcpy(b+13,regs,24); memcpy(b+37,FW,sizeof(FW)-1);
    return emitPacket(b,sizeof b);
}
// Latch time at the data-ready interrupt. The origin is immutable while
// attached. The lock prevents a torn 64-bit read on the two 32-bit cores.
void IRAM_ATTR onReady() {
    portENTER_CRITICAL_ISR(&edgeLock);
    edgeTime=uint64_t(esp_timer_get_time())-origin;
    ++edges;
    portEXIT_CRITICAL_ISR(&edgeLock);
}
static uint32_t snapshot(uint64_t* stamp) {
    portENTER_CRITICAL(&edgeLock);
    const uint32_t count=edges;
    if(stamp) *stamp=edgeTime;
    portEXIT_CRITICAL(&edgeLock);
    return count;
}
static void powerDown() {
    digitalWrite(PIN_START,LOW);
    digitalWrite(PIN_PWDN,LOW);
    digitalWrite(PIN_LED,LOW);
    running=false;prepared=false;finished=true;
}
static void beginRun() {
    prepared=false;
    if(!verifyADC()) {reportConfig();powerDown();return;}
    uint8_t b[37]={0xd6,0xa2};
    be(b+2,token,4);be(b+6,secondsRequested,4);memcpy(b+10,regs,24);b[34]=2;
    if(!emitPacket(b,sizeof b)){powerDown();return;}
    Serial.flush();
    digitalWrite(PIN_START,HIGH);
    delay(30); // Exclude startup settling.
    cmd(0x10); // RDATAC
    origin=uint64_t(esp_timer_get_time());
    attachInterrupt(digitalPinToInterrupt(PIN_READY),onReady,FALLING);
    digitalWrite(PIN_LED,HIGH);
    running=true;
}
static void finishRun(uint8_t reason) {
    detachInterrupt(digitalPinToInterrupt(PIN_READY));
    const uint64_t elapsed=uint64_t(esp_timer_get_time())-origin;
    uint64_t finalTime;
    const uint32_t total=snapshot(&finalTime);
    // A single interrupt at or beyond the acquisition limit is harmless.
    // Flag any pending in-window edge, including a late wake at shutdown.
    if(reason==COMPLETE && total!=lastHandled &&
       (total-lastHandled!=1 || finalTime<limitUs)) reason|=0x40;
    digitalWrite(PIN_START,LOW);
    cmd(0x11);
    if(!verifyADC()) reason|=0x80;
    powerDown();
    uint8_t b[37]={0xd6,0xe2};
    be(b+2,token,4);be(b+6,elapsed,5);be(b+11,total,4);be(b+15,attempts,4);
    be(b+19,skipped,4);be(b+23,races,4);be(b+27,invalid,4);be(b+31,worst,3);
    b[34]=reason;
    emitPacket(b,sizeof b);Serial.flush();
}
// US2 = CM, P/G/S, version, seconds u32, nonzero session u32, CRC16.
// One acquisition per reset. No legacy starts or unbounded acquisitions.
static void control(uint8_t ch) {
    if(used==sizeof pending){memmove(pending,pending+1,sizeof pending-1);--used;}
    pending[used++]=ch;
    if(used!=sizeof pending || pending[0]!='C'||pending[1]!='M') return;
    if(crc16(pending,12)!=getBE(pending+12,2)){prepared=false;return;}
    used=0;
    const uint8_t op=pending[2];
    const uint32_t secs=getBE(pending+4,4), nonce=getBE(pending+8,4);
    if(pending[3]!=2 || !secs || secs>MAX_SECONDS || !nonce){prepared=false;return;}
    const bool matches=secs==secondsRequested && nonce==token;
    if(running) {
        if(op=='S' && matches) finishRun(ABORTED);
        return;
    }
    if(op=='P') {
        secondsRequested=secs;token=nonce;limitUs=uint64_t(secs)*1000000ULL;
        configure();prepared=verifyADC();
        if(!reportConfig()) prepared=false;
        preparedAt=uint64_t(esp_timer_get_time());
    } else if(op=='G' && prepared && matches &&
              uint64_t(esp_timer_get_time())-preparedAt<10000000ULL) {
        beginRun();
    } else prepared=false;
}
void setup() {
    Serial.begin(BAUD);
    pinMode(PIN_PWDN,OUTPUT);pinMode(PIN_RESET,OUTPUT);pinMode(PIN_START,OUTPUT);
    pinMode(PIN_CS,OUTPUT);pinMode(PIN_READY,INPUT_PULLUP);pinMode(PIN_LED,OUTPUT);
    digitalWrite(PIN_START,LOW); digitalWrite(PIN_LED,LOW);digitalWrite(PIN_CS,HIGH);
    digitalWrite(PIN_PWDN,LOW); digitalWrite(PIN_RESET,LOW);
    delay(2000);
    adc.begin(PIN_SCLK,PIN_MISO,PIN_MOSI,PIN_CS);
    adc.beginTransaction(SPISettings(4000000,MSBFIRST,SPI_MODE1));
    digitalWrite(PIN_PWDN,HIGH);delay(1000);digitalWrite(PIN_RESET,HIGH);delay(100);
    configure();
}
void loop() {
    if(finished){delay(10);return;}
    if(Serial.available()>0) control(uint8_t(Serial.read()));
    if(!running){if(!Serial.available()) delay(1);return;}
    uint64_t t;
    const uint32_t n=snapshot(&t);
    const uint64_t now=uint64_t(esp_timer_get_time())-origin;
    if((n==lastHandled?now:t)-lastSeen>=NO_EDGE_US){finishRun(NO_EDGE);return;}
    if(now>=limitUs){finishRun(COMPLETE);return;}
    if(n==lastHandled) return;
    skipped+=n-lastHandled-1;
    lastHandled=n;lastSeen=t;
    uint8_t raw[27];
    selectADC();
    for(uint8_t &v:raw) v=adc.transfer(0);
    releaseADC();
    const uint64_t lag=uint64_t(esp_timer_get_time())-origin-t;
    if(lag>worst) worst=lag>0xffffff?0xffffff:uint32_t(lag);
    uint64_t afterTime;
    const uint32_t after=snapshot(&afterTime);
    if(after!=n || lag>=1000) {
        // Never guess which conversion a read straddling an edge belongs to.
        races+=after-n+1;lastHandled=after;lastSeen=afterTime;return;
    }
    if((raw[0]&0xf0)!=0xc0){++invalid;return;}
    uint8_t b[37]={0xd6};
    memcpy(b+1,raw,3);be(b+4,t,5);be(b+9,n,4);be(b+13,++attempts,4);
    memcpy(b+17,raw+9,18);
    if(!emitPacket(b,sizeof b)) finishRun(TX_SHORT);
}

