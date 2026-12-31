from django.core.validators import RegexValidator



phone_validator = RegexValidator(
        regex=r'^\d{10}$',
        message='Phone number must be exactly 10 digits'
    )

password_validators = RegexValidator(
    regex=r'^(?=.*\d)(?=.*[a-z])(?=.*[A-Z]).{8,}$',
    message= 'password must include 8 characters 1 uppercase 1 lowercase and 1 number'
) 

email_validators = RegexValidator(

    regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
    message = 'Incorrect email format'
)