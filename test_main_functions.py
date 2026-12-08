import pytest
import main_functions 
import helpers
import test_helper_functions
from constants.consoles import PS3, PS4, PSV, PC_EN, PC_CN, PC_JP

# -----------------------------
# Ensure that files are present in the test_files folder
# -----------------------------

PCSave = "./test_files/consoles/pc.dat"
PSVSave =  "./test_files/consoles/psv.dat"
PS3Save = "./test_files/consoles/ps3.BIN"
PS4Save =  "./test_files/consoles/ps4.BIN"

EnSave = './test_files/pc_vers/eng.dat'
JpSave = './test_files/pc_vers/jpn.dat'
CnSave = './test_files/pc_vers/t_cn.dat'

PC_EN_ROUNDS = helpers.return_rounds(PC_EN)
PC_CN_ROUNDS = helpers.return_rounds(PC_CN)
PC_JP_ROUNDS = helpers.return_rounds(PC_JP)




def test_identify_console_type():
    #assert main_functions.identify_console_file_type(PCSave) == PC_EN
    assert main_functions.identify_console_file_type(PSVSave) == PSV
    assert main_functions.identify_console_file_type(PS3Save) == PS3
    assert main_functions.identify_console_file_type(PS4Save) == PS4


def test_PC_ver_EN_conversions():
    current_ver_rounds = PC_EN_ROUNDS
    with open(EnSave, "rb") as f:
        data = bytearray(f.read()) 

    data_decrypted = test_helper_functions.create_data_decrypted(data.copy(), current_ver_rounds)

    ENtoCN = main_functions.PCtoPC(data.copy(), current_ver_rounds, PC_CN_ROUNDS)
    ENtoCN_decrypted = test_helper_functions.prepare_data_for_pc_comparison(ENtoCN, PC_CN_ROUNDS)
    assert data_decrypted == ENtoCN_decrypted 


    ENtoJP = main_functions.PCtoPC(data.copy(), current_ver_rounds, PC_JP_ROUNDS)
    ENtoJP_decrypted = test_helper_functions.prepare_data_for_pc_comparison(ENtoJP, PC_JP_ROUNDS)
    assert data_decrypted == ENtoJP_decrypted 

    

def test_PC_ver_CN_conversions():
    current_ver_rounds = PC_CN_ROUNDS
    with open(CnSave, "rb") as f:
        data = bytearray(f.read()) 

    data_decrypted = test_helper_functions.create_data_decrypted(data.copy(), current_ver_rounds)
   
    CNtoEN = main_functions.PCtoPC(data.copy(), current_ver_rounds, PC_EN_ROUNDS)
    CNtoEN_decrypted = test_helper_functions.prepare_data_for_pc_comparison(CNtoEN, PC_EN_ROUNDS)
    assert data_decrypted == CNtoEN_decrypted 

    CNtoJP = main_functions.PCtoPC(data.copy(), current_ver_rounds, PC_JP_ROUNDS)
    CNtoJP_decrypted = test_helper_functions.prepare_data_for_pc_comparison(CNtoJP, PC_JP_ROUNDS)
    assert data_decrypted == CNtoJP_decrypted 

def test_PC_ver_JP_conversions():
    current_ver_rounds = PC_JP_ROUNDS
    with open(JpSave, "rb") as f:
        data = bytearray(f.read()) 

    data_decrypted = test_helper_functions.create_data_decrypted(data.copy(), current_ver_rounds)
    
    JPtoEN = main_functions.PCtoPC(data.copy(), current_ver_rounds, PC_EN_ROUNDS)
    JPtoEN_decrypted = test_helper_functions.prepare_data_for_pc_comparison(JPtoEN, PC_EN_ROUNDS)
    assert data_decrypted == JPtoEN_decrypted 

    JPtoCN = main_functions.PCtoPC(data.copy(), current_ver_rounds, PC_CN_ROUNDS)
    JPtoCN_decrypted = test_helper_functions.prepare_data_for_pc_comparison(JPtoCN, PC_CN_ROUNDS)

    assert data_decrypted == JPtoCN_decrypted 
    

def test_PC_CN_conversions():
    current_ver_rounds = PC_CN_ROUNDS
    with open(PCSave, "rb") as f:
        data = bytearray(f.read()) 

    data_decrypted = test_helper_functions.create_data_decrypted(data.copy(), current_ver_rounds)
    
    ## PC -> PS3 -> PC
    PS3toPC_decrypted = test_helper_functions.pc_to_ps3(data.copy(), current_ver_rounds)
    assert data_decrypted == PS3toPC_decrypted

    ## PC -> PS4 -> PC
    PS4toPC_decrypted = test_helper_functions.pc_to_ps4(data.copy(), current_ver_rounds)
    assert data_decrypted == PS4toPC_decrypted

    ## PC -> PSV -> PC
    PSVtoPC_decrypted = test_helper_functions.pc_to_psv(data.copy(), current_ver_rounds)
    assert data_decrypted == PSVtoPC_decrypted


def test_PC_JP_conversions():
    current_ver_rounds = PC_JP_ROUNDS
    with open(PCSave, "rb") as f:
        data = bytearray(f.read()) 

    data_decrypted = test_helper_functions.create_data_decrypted(data.copy(), current_ver_rounds)
    
    ## PC -> PS3 -> PC
    PS3toPC_decrypted = test_helper_functions.pc_to_ps3(data.copy(), current_ver_rounds)
    assert data_decrypted == PS3toPC_decrypted

    ## PC -> PS4 -> PC
    PS4toPC_decrypted = test_helper_functions.pc_to_ps4(data.copy(), current_ver_rounds)
    assert data_decrypted == PS4toPC_decrypted

    ## PC -> PSV -> PC
    PSVtoPC_decrypted = test_helper_functions.pc_to_psv(data.copy(), current_ver_rounds)
    assert data_decrypted == PSVtoPC_decrypted



    
# Verify the decrypted content (excluding first 4 bytes)
def test_PC_conversions():
    current_ver_rounds = PC_EN_ROUNDS
    with open(PCSave, "rb") as f:
        data = bytearray(f.read()) 

    data_decrypted = test_helper_functions.create_data_decrypted(data.copy(), current_ver_rounds)
    
    ## PC -> PS3 -> PC
    PS3toPC_decrypted = test_helper_functions.pc_to_ps3(data.copy(), current_ver_rounds)
    assert data_decrypted == PS3toPC_decrypted

    ## PC -> PS4 -> PC
    PS4toPC_decrypted = test_helper_functions.pc_to_ps4(data.copy(), current_ver_rounds)
    assert data_decrypted == PS4toPC_decrypted

    ## PC -> PSV -> PC
    PSVtoPC_decrypted = test_helper_functions.pc_to_psv(data.copy(), current_ver_rounds)
    assert data_decrypted == PSVtoPC_decrypted


def test_PS3_conversions():
    with open(PS3Save, "rb") as f:
        data = bytearray(f.read()) 

    ## PS3 -> PC -> PS3
    PS3toPC = main_functions.PS3toPC(data.copy())
    PCtoPS3 = main_functions.PCtoPS3(PS3toPC)
    assert data == PCtoPS3

    ## PS3 -> PS4 -> PS3
    PS3toPS4 = main_functions.PS3toPS4(data.copy())
    PS4toPS3 = main_functions.PS4toPS3(PS3toPS4)
    assert data == PS4toPS3

    ## PS3 -> PSV -> PS3
    PS3toPSV = main_functions.PS3toPSV(data.copy())
    PSVtoPS3 = main_functions.PSVtoPS3(PS3toPSV)
    assert data == PSVtoPS3

def test_PS4_conversions():
    with open(PS4Save, "rb") as f:
        data = bytearray(f.read()) 

    ## PS4 -> PC -> PS4
    PS4toPC = main_functions.PS4toPC(data.copy())
    PCtoPS4 = main_functions.PCtoPS4(PS4toPC)
    assert data == PCtoPS4

    ## PS4 -> PS3 -> PS4
    PS4toPS3 = main_functions.PS4toPS3(data.copy())
    PS3toPS4 = main_functions.PS3toPS4(PS4toPS3)
    assert data == PS3toPS4
    

    ## PS4 -> PSV -> PS4
    PS4toPSV = main_functions.PS4toPSV(data.copy())
    PSVtoPS4 = main_functions.PSVtoPS4(PS4toPSV)
    assert data == PSVtoPS4
   
def test_PSV_conversions():
    with open(PSVSave, "rb") as f:
        data = bytearray(f.read()) 

    ## PSV -> PC -> PSV
    PSVtoPC = main_functions.PSVtoPC(data.copy())
    PCtoPSV = main_functions.PCtoPSV(PSVtoPC)
    assert data == PCtoPSV

    ## PSV -> PS3 -> PSV
    PSVtoPS3 = main_functions.PSVtoPS3(data.copy())
    PS3toPSV = main_functions.PS3toPSV(PSVtoPS3)
    assert data == PS3toPSV

    ## PSV -> PS4 -> PSV
    PSVtoPS4 = main_functions.PSVtoPS4(data.copy())
    PS4toPSV = main_functions.PS4toPSV(PSVtoPS4)
    assert data == PS4toPSV
