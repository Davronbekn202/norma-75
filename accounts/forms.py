from accounts.models import CustomUser

user1 = CustomUser.objects.create_user(
    username="ali",
    password="1234",
    phone_number="998901234567",
    birth_date="2000-01-01"
)

user2 = CustomUser.objects.create_user(
    username="vali",
    password="1234",
    phone_number="998931112233",
    birth_date="2001-05-10"
)