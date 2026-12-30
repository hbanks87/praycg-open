#pragma once
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <stdexcept>
#include <deque>
#include <vector>
#include <algorithm>
#include <string>
#include <cstdarg>
#define IRAM_ATTR
#define INPUT_PULLUP 2
#define OUTPUT 1
#define HIGH 1
#define LOW 0
#define FALLING 2
#define portMUX_INITIALIZER_UNLOCKED 0
using portMUX_TYPE=int;
static void need(bool v,const char* what){if(!v) throw std::runtime_error(what);}
static uint64_t tick=0;
static void delay(uint32_t x){tick+=1000ull*x;}
static void delayMicroseconds(uint32_t x){tick+=x;}
static int pin[40]={};
static void pinMode(int,int){}
static void digitalWrite(int,int);
static void (*handler)()=nullptr;
static int digitalPinToInterrupt(int i){return i;}
static void attachInterrupt(int i,void (*h)(),int e){need(i==27&&e==FALLING,"wrong IRQ");handler=h;}
static void detachInterrupt(int i){need(i==27,"detach");handler=nullptr;}
static void portENTER_CRITICAL(int* n){need(*n==0,"lock");++*n;}
static void portEXIT_CRITICAL(int* n){need(*n==1,"unlock");--*n;}
#define portENTER_CRITICAL_ISR portENTER_CRITICAL
#define portEXIT_CRITICAL_ISR portEXIT_CRITICAL
struct FakeSerial{
  uint32_t baud=0;
  bool partial=false;
  std::deque<uint8_t> in;
  std::vector<uint8_t> wire;
  std::string text;
  void begin(uint32_t v){baud=v;}
  void flush(){}
  int available()const{return int(in.size());}
  int read(){int v=in.front();in.pop_front();return v;}
  size_t write(const uint8_t* v,size_t n){
    need(baud==460800&&(n==37||n==71),"frame size or baud");
    if(partial){--n;partial=false;} wire.insert(wire.end(),v,v+n);return n;
  }
} Serial;

