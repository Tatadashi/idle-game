import PySimpleGUI as sg
import time

def main():
    energy = 10
    max_energy = 10

    inventory = {
        'Copper': 1,
        'Iron': 1, 
        'Diamond': 1,
        'Test Sword': 1,
        'Test Shield': 1,
        'Test Helmet': 1,
        'Test Chestplate': 1,
        'Test Leggings': 1,
        'Test Boots': 1,
        'Invisible': 0
    }

    # Helper function to convert owned items (> 0) into table rows
    def get_table_data(inv):
        return [[item, count] for item, count in inv.items() if count > 0]

    inventory_frame = sg.Frame('Inventory', [
        [sg.Table(
            values=get_table_data(inventory),
            headings=['Item', 'Qty'],
            col_widths=[40, 4],
            auto_size_columns=False,
            justification='a',
            num_rows=8,                 # Shows 8 rows at a time, scroll for more
            key='-INV-TABLE-',
            expand_x=True,
            hide_vertical_scroll=False
        )]
    ], expand_x=True)
    
    # app layout
    layout = [[sg.Text('Mine'),
               sg.OptionMenu(values=('Copper', 'Iron', 'Diamond'), default_value='Copper', key='-ORE-', size=(10, 1)),
               sg.Button('Confirm (-1 Energy)', key='-MINING-'),
               sg.Text(size=(30,2), key='-STATUS-', justification='c'),
               sg.Text(f'Energy: {energy}/{max_energy}', key='-ENERGY-')],
              [inventory_frame], 
              [sg.Column([[sg.Quit(button_color=(sg.theme_button_color()[1], sg.theme_button_color()[0]), focus=True)]], justification='r')]]

    window = sg.Window('Final Showdown', layout, margins=(100, 100))

    last_recovery_time = time.time()

    # game running
    while True:
        # This is the code that reads and updates your window
        event, values = window.read(timeout=100)

        if event in (sg.WIN_CLOSED, 'Quit'):
            break

        # energy regen
        current_time = time.time()
        if current_time- last_recovery_time >= 5.0: # regen every 5 sec
            last_recovery_time = current_time 

            if energy < max_energy:
                energy += 1
                window['-ENERGY-'].update(f'Energy: {energy}/{max_energy}')
                window['-MINING-'].update(disabled=False)
                window['-STATUS-'].update('')

        # mining
        if event == '-MINING-':
            if energy > 0:
                energy -= 1
                chosen_ore = values['-ORE-']          
                inventory[chosen_ore] += 1

                window['-INV-TABLE-'].update(values=get_table_data(inventory))
                window['-ENERGY-'].update(f'Energy: {energy}/{max_energy}')
                window['-STATUS-'].update(f'Mined {chosen_ore}!')

            if energy == 0:
                window['-MINING-'].update(disabled=True)
                window['-STATUS-'].update('Out of Energy')
    
    window.close()

if __name__ == '__main__':
    sg.theme('dark red')
    main()