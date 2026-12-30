#pragma once
static constexpr int UART_NUM_0=0;
static int uart_write_bytes(int port,const void* src,size_t n) {
    need(port==0,"UART0 only");
    return int(Serial.write(static_cast<const uint8_t*>(src),n));
}
