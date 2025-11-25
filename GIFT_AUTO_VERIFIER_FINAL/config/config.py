from config.DCs import DC_DIC
DC_name="DC_t1"
DC=DC_DIC[DC_name]
Sbox=[1,10, 4, 12, 6, 15, 3, 9, 2, 13, 11, 7, 5, 0, 8, 14]
inv_Sbox=[13, 0, 8, 6, 2, 12, 4, 11, 14, 7, 1, 10, 3, 9, 15, 5]
cons_mod=1
round_num=len(DC)
file_path=".\\"+DC_name+"\\"