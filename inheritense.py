
# # Parent Class: Course
# course_name
# price
# method → show_course()
# 👉 Child Class: ProgrammingCourse
# language
# duration
# method → show_programming_course()

# 🧑‍💻 Task:
# Create 2 programming courses
# Use super()
# Print all details

class course:
        course_name="data science"
        price="35000"
        def show_course(self):
         print("this is a parent class")
class programmingcourse(course):
        language="english"
        duration="5 months"
        def show_programming_course(self):
            print("this is a child class")
            print(self.course_name)
            print(self.price)
            super().show_course()
obj=programmingcourse()
obj.show_programming_course()
print(obj.language)
print(obj.duration)



class programming1:
     course1="dta analyst"
     course2="java full stack"
     def parent_show_details(self):
          print("parent")
          print("course1:",self.course1)
          print("course2:",self.course2)
class child(programming1):
     childcourse="python"
     def child_show_details(self):
          print("child class")
          super().parent_show_details()
obj=child()
print("this is child course:",obj.childcourse)
obj.child_show_details()

#  Camera
# camera_mp
# method → take_photo()
# 👉 Parent 2: MusicPlayer
# brand
# method → play_music()
# 👉 Child: SmartPhone
# model_name
# method → show_details()

# 🧑‍💻 Task:
# Create 2 smartphones
# Call both parent methods
# Print all features



class camera:
     camera_mp="108"
     def take_photo(self):
          print("parent1")
          print("camera_mp:",self.camera_mp)
class musicplayer:
     brand="iphone"
     def play_music(self):
          print("parent2")
          print("brand:",self.brand)
class smartphone(camera,musicplayer):
          model_name="40x"
          def show_details(self):
             print("child class")
             camera.take_photo(self)
             musicplayer.play_music(self)
obj=smartphone()
print(obj.model_name)
obj.show_details()
