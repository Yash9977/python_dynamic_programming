bill=int(input("enter bill amount:"))
discout_bill=0
if bill >= 1000:
    discout_bill=bill*0.05
if bill <1000 and bill>5000:
        discout_bill=bill*0.10
if bill <5000:
      discout_bill=bill*0.15

print("bill:",bill-discout_bill)      