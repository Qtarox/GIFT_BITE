cmake_minimum_required(VERSION 3.27)
project(GIFT_C_TOY)

set(CMAKE_CXX_STANDARD 14)

add_executable(GIFT_C_TOY
        GIFT_C.cpp
        GIFT_CNST.cpp
        GIFT_rnfunc.cpp
        KEY_SCH.cpp
        Preprocess.cpp)
