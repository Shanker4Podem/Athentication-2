from dajango.forms import ModelForm
from .models import login, courses, nav_bar, movie_card, ticket_booking, id_card, laptop, attendance, results, rapido_booking

class loginform(ModelForm):
    class meta:
        model = login
        fields = ['username', 'email', 'password']


class coursesform(ModelForm):
    class meta:
        model = courses
        fields = ['course_name', 'price']


class nav_barform(ModelForm):
    class meta:
        model = nav_bar
        fields = ['name', 'link']



class movie_cardform(ModelForm):
    class meta:
        model = movie_card
        fields = ['movie_name', 'genre', 'description', 'image', 'rating']




class ticketbookingform(ModelForm):
    class meta:
        model = ticket_booking
        fields = ['name', 'destination', 'number_of_tickets', 'date', 'time', 'phone_no']


class id_cardform(ModelForm):
    class meta:
        model = id_card
        fields = ['name', 'id_number', 'phone_no', 'address', 'image', 'organization']


class laptopform(ModelForm):
    class meta:
        model = laptop
        fields = ['brand', 'model', 'price', 'specifications', 'image']


class attendanceform(ModelForm):
    class meta:
        model = attendance
        fields = ['name', 'date', 'status']

class resultform(ModelForm):
    class meta:
        model = results
        fields = ['name', 'subject', 'internal_marks', 'external_marks', 'total_marks', 'percentage']


class rapido_bookingform(ModelForm):
    class meta:
        model = rapido_booking
        fields = ['name', 'phone_no', 'pickup_location', 'drop_location', 'vehicle_type']

