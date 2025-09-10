class Movies:
    def __init__(self, title, director, release, genre) :
        self.title = title
        self.director = director
        self.release = release
        self.genre = genre

    def view (self):
        print(f"Title : {self.title}")
        print(f"director : {self.director}")
        print(f"Release Year : {self.release}")
        print(f"Genre : {self.genre}\n")

    def update_director (self,new_director):
        self.director = new_director

movie1 = Movies('Inception', 'Christopher Nolan', 1010, 'Sci_fi')
movie2 = Movies('Inception', 'Christopher Nolan', 1024, 'Sci_fi')
movie3 = Movies('Inception', 'Christopher Nolan', 1015, 'Sci_fi')

print('______ MOVIES LIST _________')

movie1.view()
movie2.view()
movie3.view()

print('______ UPDATE DIRECTOR _________')
movie1.update_director('Jon tom')
movie1.view()