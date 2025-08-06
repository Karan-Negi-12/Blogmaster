from django.contrib.auth import get_user_model

User = get_user_model()

User.objects.create_superuser('karan', 'knegi2003@gmail.com', '123kdnegi')
