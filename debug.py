from my_app.author import Author
from my_app.magazine import Magazine
from my_app.article import Article

# Create authors
author1 = Author("Vivian")
author2 = Author("Alice")

# Create magazines
mag1 = Magazine("Tech Today", "Technology")
mag2 = Magazine("Health Weekly", "Health")

# Add articles
a1 = author1.add_article(mag1, "Python Basics")
a2 = author1.add_article(mag2, "Healthy Eating")
a3 = author2.add_article(mag1, "Advanced Python")
a4 = author1.add_article(mag1, "Intermediate Python")
a5 = author2.add_article(mag1, "Data Science 101")
a6 = author2.add_article(mag1, "Machine Learning Intro")

# Test Author methods
print("Author1 articles:", [a.title for a in author1.articles()])
print("Author1 magazines:", [m.name for m in author1.magazines()])
print("Author1 topic areas:", author1.topic_areas())

# Test Magazine methods
print("Magazine1 contributors:", [c.name for c in mag1.contributors()])
print("Magazine1 article titles:", mag1.article_titles())
print("Magazine1 contributing authors (>2 articles):", 
      [a.name for a in mag1.contributing_authors()] if mag1.contributing_authors() else None)

# Test top publisher
top = Magazine.top_publisher()
print("Top publisher:", top.name if top else None)
