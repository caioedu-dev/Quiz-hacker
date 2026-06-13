from colorama import Fore, Back, Style, init
from time import sleep
import signal
signal.signal(signal.SIGINT, signal.SIG_IGN)
init(autoreset=False, strip=False)
def ask(prompt):
    print(prompt, end='', flush=True)
    return input()
 
for letra in 'WELCOME TO THE SYSTEM THAT WILL CHANGE YOUR CONSCIOUSNESS AND YOUR VIEW OF SOCIETY.\n':
    print(Fore.RED + letra, end='', flush=True)
    sleep(0.02)
 
while True:
    n = ask(Back.RED + Fore.WHITE + 'Tell your name to our corporation: ' + Style.RESET_ALL)
    if n.strip() == '':
        print('Error, empty field.')
    elif n.isdigit():
        print('Error: Letters only please.')
    else:
        print(f'Ok,  {n}')
        break
 
def menu():
    print(Fore.RED + '=' * 35 + Style.RESET_ALL)
    print(Back.RED + Fore.WHITE + 'F S O C I E T Y  T R A I N I N G' + Style.RESET_ALL)
    print(Fore.RED + '=' * 35 + Style.RESET_ALL)
 
st = {
    'nome': n,
    'nivel': 1,
    'xp': 0,
    'dinheiro': 0,
    'pc': 'basic'
}
 
def mm(a):
    if a == '1':
        print(Fore.RED + '=' * 35 + Style.RESET_ALL)
        t = ' M I S S I O N S'
        print(Back.RED + Fore.WHITE + t.center(35) + Style.RESET_ALL)
        print(Fore.RED + '=' * 35 + Style.RESET_ALL)
    elif a == '2':
        print(Fore.RED + '=' * 35 + Style.RESET_ALL)
        t = ' S T O R E'
        print(Back.RED + Fore.WHITE + t.center(35) + Style.RESET_ALL)
        print(Fore.RED + '=' * 35 + Style.RESET_ALL)
 
menu()
 
while True:
    print('1' + Fore.RED + ' - ' + Back.RED + ' Go on a mission.' + Style.RESET_ALL)
    print('2' + Fore.RED + ' - ' + Back.RED + ' Buy upgrades. ' + Style.RESET_ALL)
    print('3' + Fore.RED + ' - ' + Back.RED + ' View status.' + Style.RESET_ALL)
    print('4' + Fore.RED + ' - ' + Back.RED + ' To go out.' + Style.RESET_ALL)
    op = ask(Fore.RED + 'Sua opção:  ' + Style.RESET_ALL)
    mm(op)
 
    if op == '1':
        print('1' + Fore.RED + ' - ' + Back.RED + ' Hack the server.' + Style.RESET_ALL)
        print('2' + Fore.RED + ' - ' + Back.RED + ' Find lost password.' + Style.RESET_ALL)
        print('3' + Fore.RED + ' - ' + Back.RED + ' Find Lost File.' + Style.RESET_ALL)
        print('4' + Fore.RED + ' - ' + Back.RED + ' be one of us.' + Style.RESET_ALL)
        print('5' + Fore.RED + ' - ' + Back.RED + ' Steal a president account.' + Style.RESET_ALL)
        print('6' + Fore.RED + ' - ' + Back.RED + ' See here the end of tuddo and where our base reigned.' + Style.RESET_ALL)
        print('7' + Fore.RED + ' - ' + Back.RED + ' exit.' + Style.RESET_ALL)
        l = ask(Fore.RED + 'Sua opção: ' + Style.RESET_ALL)
 
        if l == '1':
            if st['nivel'] >= 2:
                print('KKKKKKKKKKK beta')
               
            print(Back.RED + Fore.WHITE + 'Hint! Our test server password is related to a world-famous meme and our name.' + Style.RESET_ALL)
            while True:
                s = ask('Enter Password: ')
                if s.upper() == 'FSOCIETY67':
                    print(Fore.RED + 'you re not that bad.' + Style.RESET_ALL)
                    st['xp'] += 100
                    st['nivel'] += 1
                    st['dinheiro'] += 100
                    print('you went up 1 level and received 100 R$.')
                    break
                else:
                    q=input('NO. Wishes to continue [s/n]')
                    if q.upper() == 'N':
                        break
                
 
        elif l == '2':
            if st['nivel'] >= 2:
                while True:
                    print('Mass released.')
                    print(Back.RED + Fore.WHITE + 'Hint! year of Terry Davies death.' + Style.RESET_ALL)
                    t = ask(':  ')
                    if t == '2018':
                        print(Fore.RED + 'I liked to see.' + Style.RESET_ALL)
                        st['xp'] += 100
                        st['nivel'] += 1
                        st['dinheiro'] += 100
                        print('you went up 1 level and received 100 R$.')
                        break
                    else:
                        q=input('NO. Wishes to continue [s/n]')
                        if q.upper() == 'N':
                             break
            else:
                print('be on level 2 for this mass.')
 
        elif l == '3':
            if st['nivel'] >= 3 and st['pc'] == 'good':
                while True:
                    print(Back.RED + Fore.WHITE + 'Hint! The lost file is related to the name of the protagonist of mr.robot, syntax example: (linus.txt)' + Style.RESET_ALL)
                    e = ask(':  ')
                    if e.upper() == 'ELLIOT.TXT':
                        print(Fore.RED + 'Leaving here, you could be one of ours.' + Style.RESET_ALL)
                        st['xp'] += 100
                        st['nivel'] += 2
                        st['dinheiro'] += 200
                        print('you went up 2 level and received 200 R$.')
                        break
                    else:
                        q=input('NO. Wishes to continue [s/n]')
                        if q.upper() == 'N':
                             break
            else:
                print('be level 3 and have a good PC for this Mass')
 
        elif l == '4':
            if st['nivel'] >= 4:
                for letra in 'Here things stay would be... we followed your screen throughout this journey and met you and your entire family. This is not just a hacker simulator it is something real and developed by the best hackers at FSOCIETY in case you think it is a joke good luck.  THIS QUESTION IS DIFFICULT AND SEPARATES BEGINNERS FROM EXPERIENCED ONES.\n':
                    print(Fore.RED + letra, end='', flush=True)
                    sleep(0.02)
                while True:
                    d = ask('Name of Brazilian hacker who hacked Bayern Munich s website and fixed flaws that could compromise users:  ')
                    if d.upper() == 'DANIEL GHOST':
                        print(Back.RED + Fore.WHITE + 'You qualified as one of us.' + Style.RESET_ALL)
                        st['xp'] += 100
                        st['nivel'] += 2
                        st['dinheiro'] += 200
                        print('you went up 2 level and received 200 R$.')
                        break
                    else:
                       q=input('NO. Wishes to continue [s/n]')
                       if q.upper() == 'N':
                             break
            else:
                print('you need to be level 4 for that.')
 
        elif l == '5':
            if st['nivel'] >= 6 and st['pc'] == 'gamer and kali linux':
                for letra in 'WELCOME TO THE SYSTEM THAT WILL CHANGE YOUR CONSCIOUSNESS AND YOUR VIEW OF SOCIETY.\n':
                    print(Fore.RED + letra, end='', flush=True)
                    sleep(0.02)
                while True:
                    p = ask('who is the hacker accused of stealing information from 300 companies in 44 countries:  ')
                    if p.upper() == 'INVISIBLE GOD':
                        print(Back.RED + Fore.WHITE + 'you won the final stage.' + Style.RESET_ALL)
                        st['xp'] += 100
                        st['nivel'] += 2
                        st['dinheiro'] += 200
                        print('you went up 2 level and received 200 R$.')
                        break
                    else:
                        q=input('NO. Wishes to continue [s/n]')
                        if q.upper() == 'N':
                             break
            else:
                print('you need to be level 6 for that and have the kali linux system.')
 
        elif l == '6':
            if st['nivel'] >= 8:
                for letra in 'You arrived here, please meet us at the stake, turkeys, lets go to our base.\n':
                    print(Back.RED + Fore.WHITE + letra, end='', flush=True +  Style.RESET_ALL)
                    sleep(0.02)
            else:
                q=input('NO. Level 8')
 
        elif l == '7':
            print('Voltando ao menu principal...')
 
    elif op == '2':
        print('1' + Fore.RED + ' - ' + Back.RED + ' PC GOOD' + ' 200 R$' + Style.RESET_ALL)
        print('2' + Fore.RED + ' - ' + Back.RED + ' PC GAMER KALI LINUX' + ' 400 R$' + Style.RESET_ALL)
        z = ask(Fore.RED + 'Which one do you want:  ' + Style.RESET_ALL)
        if z == '1' and st['dinheiro'] >= 200:
            print(Fore.RED + 'the pc is yours.')
            st['pc'] = 'good'
            st['dinheiro'] -= 200
        elif z == '1' and st['pc']  == 'good':
            print(Fore.RED + 'you already have the computer' + Style.RESET_ALL)
        elif z == '1':
            print('You dont have enough money, you re going to hack fools.')
        if z == '2' and st['dinheiro'] >= 400:
            print(Fore.RED + 'the pc is yours.')
            st['pc'] = 'gamer and kali linux'
            st['dinheiro'] -= 400
        elif z == '2' and st['dinheiro'] < 400: 
            if z == '1' and st['dinheiro'] < 200:
                print('You dont have enough money, you re going to hack fools.')
 
    elif op == '3':
        print(st)
 
    elif op == '4':
        print('Obrigado por participar deste projeto. Criador: Caio')
        break