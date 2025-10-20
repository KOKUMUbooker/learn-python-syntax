class User:
    def __init__(self, email, name, password, current_job_title):
     self.email = email
     self.name = name
     self.password = password
     self.current_job_title = current_job_title

    def change_password(self, new_password):
        self.password = new_password
    
    def change_job_title(self, new_job_title):
        self.current_job_title = new_job_title

    def get_user_info(self):
       print(f"User {self.name} currently works as a {self.current_job_title}. You can contact them at {self.email}")

# All classes have an __init__() function which is the
# class' constructor

# __init__() is executed automatically, 
# whenever we create the objects from this class