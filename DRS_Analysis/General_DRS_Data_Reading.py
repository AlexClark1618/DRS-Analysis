import numpy as np
import csv

def parse_drs_data(File: "Data File (String)" , DRS_board_list:"Provide a list with board ID's (List)"):
    #This function should be able to parse an arbitrary number of DRS boards
    
    print("I'm running")

    with open(File, 'r') as f: #Readsfile
        lines = f.readlines()
    print("Lines read")

    #master_DRS_board_raw_list = [[] for _ in DRS_board_list] #Creates empty lists equal to the number of boards provided to the function
        #This could be a dictionary with board ID's as the keys, but I think its better if it can be converted to an numpy array later
    master_DRS_board_raw_list = {board: [] for board in DRS_board_list}
    for i in range(1027*len(DRS_board_list),len(lines)): #Split file into master and slave portions #Skips first event
        for keys in master_DRS_board_raw_list:
            if lines[i].startswith(f'Packet  {keys}'):
                master_DRS_board_raw_list[keys].append(lines[i+3:i+1027])
                # i += 1027

    print("Raw data listed")
    #print(master_DRS_board_raw_list[DRS_board_list[0]])
    #print(master_DRS_board_raw_list[DRS_board_list[1]])


    master_DRS_board_data_list = [[] for _ in DRS_board_list]

    for i in range(len(master_DRS_board_data_list)):
            raw_data_list = list(master_DRS_board_raw_list.values())[i] #Turns each line from the file into a usable list
            for d in raw_data_list:
                temp = []
                for l in d:
                    s = l.split('|')
                    s = [s[0].strip()] +  s[1].split(' ')
                    s = [float(w) for w in s if w != '' and w != '\n']
                    #print(s)
                    temp.append(s)

                master_DRS_board_data_list[i].append(temp)

            master_DRS_board_data_list[i] = np.array(master_DRS_board_data_list[i])

    print("Data parsed")

    #Goals:
        #I want to parse the data by voltage threshold, saving only relevant events with their event number 
    
    threshold = -10 #mV
    #BH_threshold = 

    event_list = []

    for i in range(len(DRS_board_list)): #i is cycling through different boards
        for event in range(len(master_DRS_board_data_list[i])): #event is the specific event

            #ch0 is just the sample number
            time_ch = master_DRS_board_data_list[i][event][:,1] #This provides the specific column data
            v_ch1 = master_DRS_board_data_list[i][event][:,2]
            v_ch2 = master_DRS_board_data_list[i][event][:,3]
            v_ch3 = master_DRS_board_data_list[i][event][:,4]
            v_ch4 = master_DRS_board_data_list[i][event][:,5]

            '''
            if i == num: #This should be reserved for borhole channels
                np.sum(v_ch1 < BH_threshold) > 10 or np.sum(v_ch2 < BH_threshold) > 10 or np.sum(v_ch3 < BH_threshold) > 10

            else:
            ''' 
        
            if np.sum(v_ch1 < threshold) > 10 or np.sum(v_ch2 < threshold) > 10 or np.sum(v_ch3 < threshold) > 10 or np.sum(v_ch4 < threshold) > 10:
                event_list.append(event)

                output_file_name = f'drs_board_{i+1}.csv'
                np.savetxt(output_file_name, master_DRS_board_data_list[i][event], delimiter=',', fmt='%.4f')
    print(event_list)
    #This should be later

        
    #print(master_DRS_board_raw_list)
    #print(master_DRS_board_data_list[0][0][:,1]) #Returns master board (0) or slave boards (1, etc ...)

if __name__ == "__main__":

    File = 'Run149.txt'
    DRS_board_list = ['1001', '1002']
    parse_drs_data(File, DRS_board_list)