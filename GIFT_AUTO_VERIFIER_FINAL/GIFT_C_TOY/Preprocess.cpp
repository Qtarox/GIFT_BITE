//
// Created by 25369 on 5/10/2024.
//
#include "Preprocess.h"
void nibble2bit(const uint8_t* nibble_arr, uint8_t* bits_arr)//transfer from 16 nibbles into 64 bits
{
    int tmp_nibble;
    for(int i=0;i<16;i++)
    {
        tmp_nibble=nibble_arr[i];
        for (int j=0;j<4;j++)
        {
            bits_arr[i*4+j]=tmp_nibble%2;
            tmp_nibble=tmp_nibble/2;
        }

    }
}

void bit2nibbles(uint8_t* nibble_arr, const uint8_t* bits_arr)//transfer from 16 nibbles into 64 bits
{
    int tmp_nibble;
    for(int i=0;i<64;i++)
    {
        if(i%4==0)
        {
            tmp_nibble=0;
        }
        tmp_nibble+=bits_arr[i]*int(pow(2, i%4));

        if(i%4==3)
        {
            nibble_arr[i/4]=tmp_nibble;
        }

    }
}

void reverse(uint8_t* bit_arr)
{
    int tmp;
    for (int i=0;i<64;i++)
    {
        tmp=bit_arr[i];
        bit_arr[i]=bit_arr[127-i];
        bit_arr[127-i]=tmp;
    }
}
