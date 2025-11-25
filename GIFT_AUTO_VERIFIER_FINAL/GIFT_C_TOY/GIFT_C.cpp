#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <iostream>
#include <math.h>
#include "GIFT_CNST.h"
#include "Preprocess.h"
#include "random"
#include "KEY_SCH.h"
#include "GIFT_rnfunc.h"
#include <cinttypes>//
// Created by 25369 on 3/10/2024.
//
//static std::random_device rd; // 获取随机设备种子
//static std::mt19937 eng(rd()); // 创建随机数生成器
const int N=2;
void show_4x4mat(const uint8_t *t)
{
    for(int i=0;i<16;i++)
    {
        if(i%4==0 && i!=0)
        {
            printf("\n");
        }
        printf(" %" PRIu8 "  ", t[i]);
    }
    printf("\n");
}

void show_64mat(const uint8_t *t)
{
    for(int i=0;i<64;i++)
    {
        if(i%8==0 && i!=0)
        {
            printf("\n");
        }
        printf(" %" PRIu8 "  ", t[i]);
    }
    printf("\n");
}

void show_mat_Nbit(const uint8_t *t,int size)
{
    for(int i=0;i<size;i++)
    {
        if(i%16==0 && i!=0)
        {
            printf("\n");
        }
        printf(" %" PRIu8 "  ", t[i]);

    }
    printf("\n");
}

uint8_t * Create(int len)
{
    auto *res=new uint8_t [len];
    return res;
}
void deleteArray(uint8_t* arr)
{
    delete[] arr;
}
/////////////////////////GEN_RND////////////////
void gen_rnd_plt(uint8_t *mat)//MAT IS OF 64 BIT
{
    static std::random_device rd; // 获取随机设备种子
    static std::mt19937 eng(rd()); // 创建随机数生成器
    std::uniform_int_distribution<> distr(0, 15);
    for(int i=0;i<16;i++)
    {
        int var=PLT_CONS[i][distr(eng)];
        mat[i*4]=var%2;
        mat[i*4+1]=(var/2)%2;
        mat[i*4+2]=(var/4)%2;
        mat[i*4+3]=(var/8)%2;
    }
}
void xor_delta(uint8_t* pt2,const uint8_t * pt1,const uint8_t* delta)
{
    for(int i=0;i<16;i++)
    {
        int var=delta[i];
        pt2[i*4]=pt1[i*4]^((var)%2);
        pt2[i*4+1]=pt1[i*4+1]^((var/2)%2);
        pt2[i*4+2]=pt1[i*4+2]^((var/4)%2);
        pt2[i*4+3]=pt1[i*4+3]^((var/8)%2);
    }
}
void gen_rnd_key(uint8_t *mat)
{
    static std::random_device rd; // 获取随机设备种子
    static std::mt19937 eng(rd()); // 创建随机数生成器
    std::uniform_int_distribution<> distr(0, 1);
    for(int i=0;i<128;i++)
    {

        mat[i]=distr(eng);
    }
    mat[4]=1;
    mat[8]=0;
    mat[11]=0;
    mat[12]=0;
}
///////////////////////preparation end/////////////////////////////
bool is_SAME(const uint8_t* in_trail,const uint8_t* pt1, const uint8_t *pt2)
{
    int bit_ind;
    int sb_ind;
    for(int i=0;i<64;i++)
    {
        sb_ind=15-i/4;// get the reversed index
        bit_ind=i%4;
        int bit=pt1[i]^pt2[i];
        if(((in_trail[sb_ind] >>bit_ind) & 1) != bit) {
            return false;
        }
    }

    return true;
}

//////////////////////calculate the prob //////////////////////////


void round_function(uint8_t* text, const uint8_t* U, const uint8_t* V, const int rn)
// given round number and 32 bits subkey U, V. output the encrypted text
{
    SBOX_Sub(text);
//    printf("after SBOX:\n");
//    show_64mat(text);
    text_permutation(text);
//    printf("after PERMU:\n");
//    show_64mat(text);
    add_round_key(text,U,V);
    add_round_cnst(text,rn);
//    printf("after add round key:\n");
//    show_64mat(text);

}

void GIFT_encry(uint8_t* text, const int rn, uint8_t* U, uint8_t * V, uint8_t* key_128)
{
    for(int r=0;r<rn;r++)
    {
        key_schedule(U,V,key_128);
        round_function(text,U,V,r);
        printf("after %d round encryption:\n",r+1);
        show_64mat(text);
    }

}

bool checkTrail(uint8_t* pt1, uint8_t* pt2, uint8_t* key_128, uint8_t* U,  uint8_t* V)
//given a key, and two plaintexts pt1, pt2
{
    for(int i=0;i<N;i++)
    {
        key_schedule(U,V,key_128);
        round_function(pt1,U,V,i);
        round_function(pt2,U,V,i);
//        show_64mat(pt1);
//        printf("\n");
//        show_64mat(pt2);
//        printf("\n");
        if(!is_SAME(T[i+1],pt1,pt2))
        {

            return false;
        }
    }
    return true;
}

void calculate_prob(uint8_t* key_1, int exp_times,uint8_t* pt1,uint8_t* pt2,uint8_t* delta, uint8_t *U, uint8_t* V)
{
    int count=0;
    gen_rnd_key(key_1);
    for(int k=0;k<8;k++)
    {
        printf("running loop %d: ", k);
    for(int i=0;i<exp_times;i++)
    {
        gen_rnd_plt(pt1);// todo: generate the plaintext 1
        xor_delta(pt2,pt1,delta);// todo: use differential get plaintext2: delta+plt1=plt2
        if(checkTrail(pt1,pt2,key_1, U , V ))
        {
            count++;
//            show_mat_Nbit(key_1,128);
//            printf("find %d cases",count);
        }
    }}

    printf("valid plaintext frequency : %d  ",count);
}

//===========================================================================
/*1. get one fixed key
 *2. get the plaintext pair, from the plt_cnst
 *3. encrypt each one plt1, plt2
 *4. check is valid or not
 *
 *
 *
 *
 *
 */
uint8_t delta[16]={0,5,5,5,5,0,12,0,0,0,0,0,0,12,12,0};
uint8_t delta1[16]={6,0,0,0, 0,0,0,0, 12,0,0,0, 0,0,0,0};
int main()
{
    long long exp_times=1<<30;
    uint8_t tst_trail[16]={0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,3};
    uint8_t * U= Create(16);
    uint8_t * V= Create(16);
    uint8_t * show_docker= Create(16);
    uint8_t * key_1= Create(128);
    uint8_t * tst= Create(64);
    uint8_t * tst2= Create(64);
    uint8_t * pt1= Create(64);
    uint8_t *pt2= Create(64);


//    GIFT_encry(tst,1,U,V,key_1);
//  bit2nibbles(show_docker,tst);
//  show_4x4mat(show_docker);
// start experiment of exp_times, fixed key's value, get random plaintext for exp_times
    calculate_prob(key_1,exp_times,pt1,pt2,delta,U,V);
    deleteArray(tst2);
    deleteArray(tst);
    deleteArray(U);
    deleteArray(V);
    deleteArray(key_1);
    deleteArray(show_docker);
    deleteArray(pt1);
    deleteArray(pt2);
//  printf("%s","This is C code for testing GIFT-64 trails\n");
//  printf("%d",a);
}