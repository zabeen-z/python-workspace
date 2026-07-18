# Can u change the self parameter inside a class to something else (say "harry") 
# try to change self to "slf" or "harry" and see the effect



from random import randint

class Train:
    def __init__(self, trainNo):
        self.trainNo = trainNo

    def book(self, fro, to):
        print(f"Ticket is booked in train no:{self.trainNo} from {fro} to {to}")

    def getStatus(self):
        print(f"Train no:{self.trainNo} is running on time")

    def getFare(self, fro, to):
        print(f"TicketFare in train no:{self.trainNo} from {fro} to {to} is {randint(222,55555)}")



t=Train(12399) 
t.book("Rampure","Delhi")
t.getStatus()
t.getFare("Rampure","Delhi")
