## 6.100A PSet 1: Part C
## Name:
## Time Spent:
## Collaborators:

##############################################
## Get user input for initial_deposit below ##
##############################################

initial_deposit = float(input("Enter the initial deposit: "))


#########################################################################
## Initialize other variables you need (if any) for your program below ##
#########################################################################

cost_of_dream_home = 800000
portion_down_payment = 0.25
down_payment = cost_of_dream_home * portion_down_payment


##################################################################################################
## Determine the lowest rate of return needed to get the down payment for your dream home below ##
##################################################################################################


low = 0 
high = 1

steps = 0

if initial_deposit >= down_payment - 100:
    r = 0.0
elif initial_deposit * (1 + (high/12))**36 < down_payment - 100:
    r = None
else:
    r = (high+low) / 2
    steps = 1
    while abs(initial_deposit * (1 + (r/12))**36 - down_payment) >= 100:
        
        if initial_deposit * (1 + (r/12))**36 >= down_payment:
            high = r
        else:
            low = r
            
        r = (high + low) / 2
        steps += 1
        # print(f"Best savings rate: {r}.")
        # print(f"Steps in bisection search: {steps}.")
    


print(f"Best savings rate: {r}.")
print(f"Steps in bisection search: {steps}.")














    