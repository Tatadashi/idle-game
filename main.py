import PySimpleGUI as sg
import time

def main():
    energy = 10
    max_energy = 10

    layout = [[sg.Text('Mine'),
               sg.OptionMenu(values=('Copper', 'Iron', 'Diamond'), default_value='Copper', size=(10, 1)),
               sg.Button('Confirm (-1 Energy)', key='-MINING-'),
               sg.Text(size=(20,1), key='-STATUS-', justification='c', pad=(150,0)),
               sg.Text(f'Energy: {energy}/{max_energy}', key='-ENERGY-')],

              [sg.Column([[sg.Quit(button_color=(sg.theme_button_color()[1], sg.theme_button_color()[0]), focus=True)]], justification='r')]]

    window = sg.Window('Final Showdown', layout)

    last_recovery_time = time.time()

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
                window['-MINING-'].update(disabled=False)
                energy -= 1
                window['-ENERGY-'].update(f'Energy: {energy}/{max_energy}')

            if energy == 0:
                window['-MINING-'].update(disabled=True)
                window['-STATUS-'].update('Out of Energy')
    
    window.close()

if __name__ == '__main__':
    sg.theme('dark red')
    main()