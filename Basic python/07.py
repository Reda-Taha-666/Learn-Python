"""" حساب عدد الثواني  """

seconds = int(input("Enter the duration in seconds : "))
print(f"The duration is : {seconds // 3600} hours , {seconds % 3600 // 60} minutes , and {seconds % 60} seconds")
#-----------------------------------------------------------------------------------------------------------------