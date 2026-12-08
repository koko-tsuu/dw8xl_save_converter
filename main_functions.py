import os
from constants.consoles import PC_CN, PC_EN, PC_JP, PS3, PS4, PSV
from constants.game_folders import PC_CN_FOLDER, PC_EN_FOLDER, PC_JP_FOLDER
from helpers import build_encrypted_file, build_decrypted_file, build_encrypted_file_onlystage4, build_decrypted_file_onlystage4, prepend_4_zero_bytes, remove_first_4_bytes, pad_to_size, set_eof_to_zero, truncate, set_magic_number, return_rounds



# -----------------------------
# TYPE -> TYPE CONVERT + ENCRYPTION/DECRYPTION
# -----------------------------

    # Notes:
    # PC: addtl encryption, B7F48
    # PS3: encrypted, B7F44
    # PS4: unencrypted, D0F44
    # PSVITA: unencrypted, B7F44

def identify_pc_ver_type(filepath):
    if PC_EN_FOLDER in filepath:
        return PC_EN
    elif PC_CN_FOLDER in filepath:
            return PC_CN
    elif PC_JP_FOLDER in filepath:
        return PC_JP
    
    return ""

def identify_console_file_type(filepath):
    try:
        # Checks the file offset to identify the console type
        with open(filepath, 'rb') as f:
            f.seek(0, os.SEEK_END)  # Move to the end of the file
            last_offset = f.tell() 

        # +1 for actual EOF
        if (last_offset == 0xB7F48 + 0x1):
            return identify_pc_ver_type(filepath)
        
        # either PS3 or PSV
        elif (last_offset == 0xB7F44 + 0x1):

            # PS3's magic number is encrypted, PSV's not
            magic_num = [0xF0, 0x02, 0x10, 0x13, 0x09]

            with open(filepath, 'rb') as f:
                data = bytearray(f.read())

            for i in range(5):
                if (data[0x0+i] != magic_num[i]):
                    return PS3
                    
            return PSV
        
        elif (last_offset == 0xD0F44 + 0x1):
            return PS4
        
        return ""
        
    except: 
        return ""
        


def convert(input_path, output_path, input_type, output_type):
    with open(input_path, "rb") as f:
        data = bytearray(f.read())

    if "PC" in input_type:
        rounds = return_rounds(input_type)

        if output_type == PS3:
            data = PCtoPS3(data, rounds)

        elif output_type == PS4:
            data = PCtoPS4(data, rounds)
        
        elif output_type == PSV:
            data = PCtoPSV(data, rounds)

        elif "PC" in output_type:
            data = PCtoPC(data, rounds, return_rounds(output_type))

    elif input_type == PS3:
        if "PC" in output_type:
            data = PS3toPC(data, return_rounds(output_type))

        elif output_type == PS4:
            data = PS3toPS4(data)
        
        elif output_type == PSV:
            data = PS3toPSV(data)

    elif input_type == PS4:
        if "PC" in output_type:
            data = PS4toPC(data, return_rounds(output_type))

        elif output_type == PS3:
            data = PS4toPS3(data)

        elif output_type == PSV:
            data = PS4toPSV(data)

    elif input_type == PSV:
        if "PC" in output_type:
            data = PSVtoPC(data, return_rounds(output_type))

        if output_type == PS3:
            data = PSVtoPS3(data)
        
        elif output_type == PS4:
            data = PSVtoPS4(data)

    with open(output_path, "wb") as f:
        f.write(data)



def PCtoPS3(data, rounds = 3): 
    # PC: addtl encryption, B7F48
    # PS3: encrypted, B7F44
    
    data = decrypt_PC(data, rounds)
    data = encrypt_PS3(data)
    
    return data

def PCtoPC(data, roundsFrom, roundsTo):
    data = decrypt_PC(data, roundsFrom)
    
    # encrypt
    data = build_encrypted_file(data, roundsTo)

    return data


def PCtoPS4(data, rounds = 3):
    # PC: addtl encryption, B7F48
    # PS4: unencrypted, D0F44

    # PC save file is encrypted, decrypt it first
    data = decrypt_PC(data, rounds)

    # first 4 bytes are unnecessary + padding
    data = remove_first_4_bytes(data)
    data = pad_to_size(data)
    data = set_eof_to_zero(data)

    return data

 
    
def PCtoPSV(data, rounds = 3):
    # PC: addtl encryption, B7F48
    # PSVITA: unencrypted, B7F44

    # PC save file is encrypted, decrypt it first
    data = decrypt_PC(data, rounds)

    # first 4 bytes are unnecessary for PSVITA
    data = remove_first_4_bytes(data)

    return data



def PS3toPC(data, rounds = 3):
    # PS3: encrypted, B7F44
    # PC: addtl encryption, B7F48
    
    data = decrypt_PS3(data)
    data = set_magic_number(data, True)
    # encrypt
    data = build_encrypted_file(data, rounds)

    return data


def PS3toPS4(data):
    # PS3: encrypted, B7F44
    # PS4: unencrypted, D0F44

    data = decrypt_PS3(data)

    data = remove_first_4_bytes(data)

    data = pad_to_size(data)

    data = set_magic_number(data, False)

    data = set_eof_to_zero(data)

    return data


def PS3toPSV(data):
    # PS3: encrypted, B7F44
    # PSVITA: unencrypted, B7F44
    data = decrypt_PS3(data)
    data = remove_first_4_bytes(data)
    data = set_magic_number(data, False)

    return data




def PS4toPC(data, rounds = 3):
    # PS4: unencrypted, D0F44
    # PC: addtl encryption, B7F48

    # truncate
    data = truncate(data, 0xB7F45)
    data = prepend_4_zero_bytes(data)
    data = set_magic_number(data, True)

    # encrypt
    data = build_encrypted_file(data, rounds)

    return data

def PS4toPS3(data):
    # PS4: unencrypted, D0F44
    # PS3: encrypted, B7F44
    data = truncate(data, 0xB7F45)
    data = prepend_4_zero_bytes(data)
    data = set_magic_number(data, True)
    data = encrypt_PS3(data)

    return data


def PS4toPSV(data):
    # PS4: unencrypted, D0F44
    # PSVITA: unencrypted, B7F44
    data = set_magic_number(data, False)
    data = truncate(data, 0xB7F45)

    return data




def PSVtoPC(data, rounds = 3):
    # PSVITA: unencrypted, B7F44
    # PC: addtl encryption, B7F48
    
    # PSVITA's file is already decrypted
    # Append 4 bytes
    data = prepend_4_zero_bytes(data)

    data = set_magic_number(data, True)

    # now we need to encrypt it
    data = build_encrypted_file(data, rounds)

    return data


def PSVtoPS3(data):
    # PSVITA: unencrypted, B7F44
    # PS3: encrypted, B7F44
    data = prepend_4_zero_bytes(data)
    data = set_magic_number(data, True)
    data = encrypt_PS3(data)

    return data

def PSVtoPS4(data):
    # PSVITA: unencrypted, B7F44
    # PS4: unencrypted, D0F44
 
    # PSVITA's file is already decrypted
    # data only needs to be appended
    data = set_magic_number(data, False)
    data = pad_to_size(data)

    return data




# -----------------------------
# helper functions / reusable code
# -----------------------------


def decrypt_PC(data, rounds):
    data = build_decrypted_file(data, rounds)
    data = set_magic_number(data, True)
    return data

def encrypt_PS3(data):
    data = build_encrypted_file_onlystage4(data)
    data = remove_first_4_bytes(data)
    return data

def decrypt_PS3(data):
    data = prepend_4_zero_bytes(data)
    data = set_magic_number(data, True)
    data = build_decrypted_file_onlystage4(data)
    return data
