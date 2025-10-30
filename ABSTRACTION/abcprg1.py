from abc import ABC,abstractmethod

class Notify(ABC):
    @abstractmethod
    def send(self):
        pass
class SMS(Notify):
    def send(self):
        return "send sms"
class Email(Notify):
    def send(self):
        return "send email"
for p in [SMS(),Email()]:
    print(p.send())