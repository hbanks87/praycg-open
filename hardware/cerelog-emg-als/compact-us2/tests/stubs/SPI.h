#pragma once
#define VSPI 3
#define MSBFIRST 1
#define SPI_MODE1 1
struct SPISettings {
  SPISettings(int s,int order,int m){need(s==4000000&&order==1&&m==1,"wrong SPI");}
};
static bool selected=false,continuous=false,inject=false,external=false;
static int idx=0,opcode=0,fault=-1;
static uint8_t regFile[24]={0x3e}, frame[27]={0xc0}, flipMask=1;
static void digitalWrite(int p,int v) {
    pin[p]=v;
    if(p!=5)return;
    if(v==0){need(!selected,"overlap");selected=true;idx=0;}
    else {
        if(selected && continuous && idx>1)need(idx==27,"full ADS frame required");
        selected=false;
    }
}
struct SPIClass {
  explicit SPIClass(int v){need(v==3,"SPI bus");}
  void begin(int a,int b,int c,int d){need(a==18&&b==19&&c==23&&d==5,"pins");}
  void beginTransaction(SPISettings){}
  uint8_t transfer(uint8_t v) {
    need(selected&&pin[13]&&pin[12],"SPI while unpowered");tick+=2;
    int i=idx++;
    if(i==0 && v==0x11){continuous=false;return 0;}
    if(i==0 && v==0x10){need(pin[14],"start not asserted");continuous=true;return 0;}
    if(continuous) {
        need(i<27&&v==0,"RDATAC");
        if(inject&&i==10){inject=false;handler();}
        return frame[i];
    }
    if(!i){opcode=v;return 0;}
    if((opcode&0xe0)==0x40){
        int a=opcode&31;
        need(a>=1&&a<=23&&i<3,"write index");
        if(i==1)need(!v,"write length");
        else {
            if(a>=5&&a<=12&&((v&7)!=1&&(v&7)!=5))external=true;
            regFile[a]=v;
        }
        return 0;
    }
    need(opcode==0x20 && i<=25,"read index");
    if(i==1){need(v==23,"read size");return 0;}
    return regFile[i-2]^(fault==i-2?flipMask:0);
  }
};

