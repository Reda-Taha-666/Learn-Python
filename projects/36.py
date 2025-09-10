done_task = []
orgoing_task = []
tasks_list = input("Please type the task for today separated by a comman : ").split(', ')
for task in tasks_list:
    print('\n',task ,'\n')
    done = input(f'Did you finish {task}  alred.? ( yes or no ): ' ).lower()
    if done == 'yes':
        print('Nice Jop \n')
        done_task.append(task)
    else:
        print('Try not to put it off \n')
        orgoing_task.append(task)
    print('----------------------------------------------------')
today = input("Do you esnt to drr your todsy's progress? ( yes or no ): ")
if today == 'yes':
    print("\n                        *********** Done Tasks **********\n"                   ,done_task ,'\n'
          '\n                        ********** Orgoing Tasks *********\n'                  ,orgoing_task,'\n')
else:
    exit()
    