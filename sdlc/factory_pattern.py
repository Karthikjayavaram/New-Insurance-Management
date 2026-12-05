
 
class HealthInsurance:

    def get_policy(self):
        return "Health Insurance Policy Created"


class LifeInsurance:

    def get_policy(self):
        return "Life Insurance Policy Created"


class VehicleInsurance:

    def get_policy(self):
        return "Vehicle Insurance Policy Created"

class InsuranceFactory:

    @staticmethod
    def create_insurance(insurance_type):
        if insurance_type == "health":
            return HealthInsurance()
        elif insurance_type == "life":
            return LifeInsurance()
        elif insurance_type == "vehicle":
            return VehicleInsurance()
        else:
            return None
# Customer selects insurance type
insurance_type = "health"

policy = InsuranceFactory.create_insurance(insurance_type)
print(policy.get_policy())
