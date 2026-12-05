class HealthInsurance:

    def get_policy(self):
        return "Health Insurance"



class AccidentalCover:
    def __init__(self,policy):
        self.policy = policy        
    
    def get_policy(self):
        return f"{self.policy.get_policy()} with Accidental Cover"

class CriticalCover:
    def __init__(self,policy):
        self.policy = policy        
    
    def get_policy(self):
        return f"{self.policy.get_policy()} with Critical Cover"

policy = HealthInsurance()
print(policy.get_policy())

policy = AccidentalCover(policy)
print(policy.get_policy())

policy = CriticalCover(policy)  
print(policy.get_policy())
