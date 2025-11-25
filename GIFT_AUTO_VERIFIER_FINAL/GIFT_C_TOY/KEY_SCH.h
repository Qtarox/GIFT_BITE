//
// Created by 25369 on 3/10/2024.
//

#ifndef GIFT_C_TOY_KEY_SCH_H
#define GIFT_C_TOY_KEY_SCH_H
#include <stdint.h>
void key_permu(uint8_t* key_128);
void key_schedule(uint8_t* U, uint8_t* V, uint8_t* key_128);
#endif //GIFT_C_TOY_KEY_SCH_H
