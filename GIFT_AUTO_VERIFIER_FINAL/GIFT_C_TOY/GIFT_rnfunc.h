//
// Created by 25369 on 3/10/2024.
//


#ifndef GIFT_C_TOY_GIFT_RNFUNC_H
#define GIFT_C_TOY_GIFT_RNFUNC_H

#include <stdint.h>
#include <math.h>
#include "stdio.h"
#include "string"
void text_permutation(uint8_t* text);
void add_round_key(uint8_t*text , const uint8_t* U, const uint8_t* V);
void SBOX_Sub(uint8_t * text);
void add_round_cnst(uint8_t* text, const int rn);
#endif //GIFT_C_TOY_GIFT_RNFUNC_H
