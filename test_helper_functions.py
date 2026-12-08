import helpers
import main_functions


def create_data_decrypted(data, rounds):

    data_decrypted = helpers.build_decrypted_file(data, rounds)
    data_decrypted = helpers.remove_first_4_bytes(data_decrypted) # first four bytes are seed, so we remove them for comparison
    data_decrypted = helpers.set_magic_number(data_decrypted, False) # set magic number for comparison
    data_decrypted = helpers.set_eof_to_zero(data_decrypted) # set EOF to zero for comparison

    return data_decrypted

def prepare_data_for_pc_comparison(data, rounds):
    data = helpers.build_decrypted_file(data, rounds)
    data = helpers.remove_first_4_bytes(data)
    data = helpers.set_eof_to_zero(data)

    return data

def pc_to_ps3(data, rounds):
    PCtoPS3 = main_functions.PCtoPS3(data, rounds)
    PS3toPC = main_functions.PS3toPC(PCtoPS3, rounds)
    PS3toPC_decrypted = prepare_data_for_pc_comparison(PS3toPC, rounds)

    return PS3toPC_decrypted

def pc_to_ps4(data, rounds):
    PCtoPS4 = main_functions.PCtoPS4(data, rounds)
    PS4toPC = main_functions.PS4toPC(PCtoPS4, rounds)
    PS4toPC_decrypted = prepare_data_for_pc_comparison(PS4toPC, rounds)

    return PS4toPC_decrypted

def pc_to_psv(data, rounds):
    PCtoPSV = main_functions.PCtoPSV(data, rounds)
    PSVtoPC = main_functions.PSVtoPC(PCtoPSV, rounds)
    PSVtoPC_decrypted = prepare_data_for_pc_comparison(PSVtoPC, rounds)

    return PSVtoPC_decrypted