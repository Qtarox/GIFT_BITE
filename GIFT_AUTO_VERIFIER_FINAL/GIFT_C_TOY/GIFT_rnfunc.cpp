//
// Created by 25369 on 3/10/2024.
//
#include "GIFT_rnfunc.h"
#include "GIFT_CNST.h"

//================================round-function=============================
void text_permutation(uint8_t* text)// 64 bits array
{
    uint8_t map[64];
    for(int i=0;i<64;i++)
    {
        map[i]=4*(i/16)+16*((3*((i%16)/4)+i%4)%4)+i%4;
    }
    uint8_t tmp_txt[64];
    for(int i=0;i<64;i++)
    {
        tmp_txt[map[i]]=text[i];
    }
    for(int i=0;i<64;i++)
    {
        text[i]=tmp_txt[i];
    }
}
void add_round_cnst(uint8_t* text, const int rn)//rnd_cnst is a 48 6-bits array
{
    int rn_cnst=GIFT64_CNST[rn];
    uint8_t tmp_cnst[6];
    for(int i=0;i<6;i++)
    {
        tmp_cnst[i]=rn_cnst%2;
        rn_cnst=rn_cnst/2;
    }
    text[3]=text[3]^tmp_cnst[0];
    text[7]=text[7]^tmp_cnst[1];
    text[11]=text[11]^tmp_cnst[2];
    text[15]=text[15]^tmp_cnst[3];
    text[19]=text[19]^tmp_cnst[4];
    text[23]=text[23]^tmp_cnst[5];
    text[63]=text[63]^1;
}

void add_round_key(uint8_t*text , const uint8_t* U, const uint8_t* V)
{
    for(int i=0;i<16;i++)
    {
        text[4*i]=text[4*i]^U[i];
        text[4*i+1]=text[4*i+1]^V[i];

    }
}

void SBOX_Sub(uint8_t * text)
{
    uint8_t tmp_txt[64];
    int tmp_sum=0;
    int tmp_input=0;
    int tmp_output=0;
    for(int i=0;i<64;i++)
    {
        if(i%4==0)
        {
//            printf("the sum: %d \n", tmp_sum);
            tmp_sum=0;
        }
        tmp_sum=tmp_sum+text[i]*int(pow(2, i%4));
        if(i%4==3)
        {
            tmp_input=tmp_sum;
            tmp_output=SBOX[tmp_input];
            tmp_txt[i-3]=(tmp_output)%2;
            tmp_txt[i-2]=(tmp_output/2)%2;
            tmp_txt[i-1]=(tmp_output/4)%2;
            tmp_txt[i]=(tmp_output/8)%2;

        }

    }
    for(int i=0;i<64;i++)
    {
        text[i]=tmp_txt[i];
    }
}