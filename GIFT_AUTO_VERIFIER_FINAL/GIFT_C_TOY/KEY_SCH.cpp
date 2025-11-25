//
// Created by 25369 on 3/10/2024.
//
#include "KEY_SCH.h"
void key_permu(uint8_t* key_128)
{
    uint8_t tmp[32];
    for(int i=0;i<16;i++)
    {
        tmp[i]=key_128[(i+12)%16];
        tmp[i+16]=key_128[(i+2)%16+16];

    }
    for(int i=0;i<96;i++)
    {
        key_128[i]=key_128[i+32];
    }
    for(int i=0;i<32;i++) {
        key_128[96 + i] = tmp[i];
    }

}
void key_schedule(uint8_t* U, uint8_t* V, uint8_t* key_128)
{

    key_permu(key_128);

    for(int i=0;i<16;i++)
    {
        U[i]=key_128[16+i];
        V[i]=key_128[i];
    }
}