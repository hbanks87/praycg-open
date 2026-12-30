// Run the exact Arduino source against simulated hardware. No devices.
#include <fstream>
#include <iostream>
#include "../firmware/Cerelog_V1_EMG3_EOG2_ALS1_1k_US2/Cerelog_V1_EMG3_EOG2_ALS1_1k_US2.ino"
static const uint32_t key=0x74657374;
static void request(uint8_t op,uint32_t seconds=30,uint32_t k=key,bool bad=false,uint8_t version=2){
    uint8_t b[14]={'C','M',op,version};
    be(b+4,seconds,4);be(b+8,k,4);be(b+12,crc16(b,12),2);
    if(bad)b[12]^=1;
    for(auto x:b){Serial.in.push_back(x);loop();}
}
static void safe(){need(!running&&!handler&&!pin[14]&&!continuous,"unexpected start");}
static void save(const std::string& p,const std::string& suffix){
    std::ofstream f(p+suffix,std::ios::binary);
    f.write(reinterpret_cast<const char*>(Serial.wire.data()),Serial.wire.size());
    f.close();need(bool(f),"fixture write");Serial.wire.clear();
}
int main(int argc,char** argv){
  try {
    need(argc==3||argc==4,"usage scenario prefix [D1-raw-file]");
    const std::string which=argv[1],dest=argv[2];
    if(which=="wrap")tick=(1ull<<32)-5000000;
    setup();safe();
    need(Serial.baud==460800&&external,"baud or external mode");
    need(crc16(reinterpret_cast<const uint8_t*>("123456789"),9)==0x29b1,"crc16");
    if(which=="guards"){
        uint8_t legacy[]={0xaa,0xbb,2,0,0,0,0,1,6,9,0xcc,0xdd,'S','T','P',3,0,30,1,2,3,4,0,0};
        for(uint8_t z:legacy)control(z);
        safe();need(!prepared,"legacy handshake");
        request('G');safe();
        request('P',0);request('G',0);safe();
        request('P',86401);request('G',86401);safe();
        request('P',30,0);request('G',30,0);safe();
        request('P',30,key,true);request('G');safe();
        request('P');request('G',30,key,true);safe();
        request('P');request('G',30,key,false,1);safe();
        request('P');request('G',30,key+1);safe();
        request('P');request('G',360);safe();
        request('P');delay(10001);request('G');safe();
        Serial.partial=true;request('P');request('G');safe();
        int tested=0;
        for(int a=0;a<24;a++){
            if(a>=18&&a<=20)continue;
            for(int bit=0;bit<8;bit++){
                fault=a;flipMask=uint8_t(1<<bit);
                request('P');
                if(a==3&&bit==0){need(prepared,"read only status rejected");continue;}
                need(!prepared,"bad readback accepted");request('G');safe();tested++;
            }
        }
        need(tested==167,"fault count");
        fault=-1;request('P');fault=7;request('G');safe();
        need(finished&&!pin[13],"recheck before start");
        std::cout<<"guards rejected "<<tested<<" register bit faults and invalid handshakes\n";return 0;
    }
    uint32_t secs=which=="day"?86400:which=="long"||which=="replay"?360:30;
    request('P',secs);
    need(prepared&&regFile[1]==0xb4&&regFile[2]==0xd0&&regFile[3]==0xe8&&!regFile[4],"global");
    for(int ch=1;ch<=8;ch++)need(regFile[ch+4]==(ch<3?0x81:ch==5?0:0x60),"mux/gain");
    for(int r=13;r<=23;r++)need(!regFile[r],"bias routing");
    save(dest,".cfg");
    request('G',secs);
    need(running&&handler&&continuous&&pin[14]&&origin==tick,"start");
    uint64_t base=tick;
    if(which=="stall"){tick+=501000;loop();}
    else if(which=="stop"){
        request('S',secs,key+1);need(running,"wrong session stop");
        request('S',secs,key,true);need(running,"bad crc stop");request('S',secs);
    } else if(which=="day"){
        // Seek to the last milliseconds of a day. No 24 h stability claim.
        need(limitUs==86400000000ULL,"duration overflow");
        edges=lastHandled=attempts=86399998u;
        lastSeen=limitUs-2500;
        for(int j:{1500,500}){tick=base+limitUs-j;handler();loop();}
        tick=base+limitUs;loop();
    } else if(which=="replay"){
        need(argc==4,"C4 path");std::ifstream in(argv[3],std::ios::binary);
        need(in.get()==0,"D1 prefix");
        uint8_t d[37];bool foot=false;
        while(in.read(reinterpret_cast<char*>(d),sizeof d)){
            need(d[0]==0xd3&&crc16(d,35)==getBE(d+35,2),"D1 crc");
            if(d[1]==0x9e){foot=true;break;}
            need(d[1]==0x9b&&getBE(d+2,3)==attempts+1&&getBE(d+5,3)==edges+1,"D1 sequence");
            tick=base+getBE(d+8,4);
            memcpy(frame,d+14,3);memcpy(frame+9,d+17,18);
            handler();loop();need(running,"early end");
        }
        need(foot&&in.peek()==EOF&&attempts==359715,"C4 count");
        tick=base+limitUs;loop();
    } else {
        for(uint32_t j=0;running && j<=secs*1000+2;j++){
            uint64_t us=500+j*1000ULL+(which=="long"?(j*917ULL/1000):0);
            tick=base+std::min(us,limitUs);
            if(us>=limitUs){
                if(which=="badpost")fault=2;
                if(which=="boundary")handler();
                if(which=="pending"){tick-=10;handler();tick+=10;}
                loop();break;
            }
            if(j==1234){
                if(which=="skip") {handler();continue;}
                if(which=="race") inject=true;
                if(which=="status") frame[0]=0x40;
                if(which=="write")Serial.partial=true;
                if(which=="late"){handler();tick+=945;loop();continue;}
                if(which=="noirq")continue;
            } else frame[0]=0xc0;
            for(int ch=1;ch<=8;++ch)be(frame+ch*3,uint32_t(ch%2?int(j+ch):-int(j+ch)),3);
            if(!j){be(frame+9,0x800000,3);be(frame+12,0x7fffff,3);}
            handler();loop();
        }
    }
    need(finished&&!running&&!handler&&!continuous&&!pin[14]&&!pin[13],"shutdown");
    auto bytes=Serial.wire.size();
    loop();need(bytes==Serial.wire.size(),"after end");
    need(bytes>=37&&Serial.wire[bytes-36]==0xe2,"footer");
    uint8_t reason=Serial.wire[bytes-3];
    need(reason==(which=="stall"?1:which=="write"?2:which=="badpost"?128:which=="stop"?4:which=="pending"?64:0),"reason");
    need(skipped==(which=="skip")&&races==(which=="race"?2u:which=="late"?1u:0u)&&invalid==(which=="status"),"counts");
    save(dest,".raw");
    std::cout<<which<<" attempts "<<attempts<<" bytes "<<bytes<<" reason "<<int(reason)<<"\n";
    return 0;
  }catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
}

