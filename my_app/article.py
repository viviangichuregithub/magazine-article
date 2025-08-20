class Article:
    def __init__(self, author, magazine, title):
        # Local imports to avoid circular import
        from my_app.author import Author
        from my_app.magazine import Magazine

        if not isinstance(author, Author):
            raise Exception("author must be an Author instance")
        if not isinstance(magazine, Magazine):
            raise Exception("magazine must be a Magazine instance")
        if not isinstance(title, str) or not (5 <= len(title) <= 50):
            raise Exception("title must be a string between 5 and 50 characters")

        self._author = author
        self._magazine = magazine
        self._title = title

        author._articles.append(self)
        magazine._articles.append(self)

    @property
    def title(self):
        return self._title

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, new_author):
        from my_app.author import Author
        if not isinstance(new_author, Author):
            raise Exception("author must be an Author instance")
        if self._author and self in self._author._articles:
            self._author._articles.remove(self)
        self._author = new_author
        new_author._articles.append(self)

    @property
    def magazine(self):
        return self._magazine

    @magazine.setter
    def magazine(self, new_magazine):
        from my_app.magazine import Magazine
        if not isinstance(new_magazine, Magazine):
            raise Exception("magazine must be a Magazine instance")
        if self._magazine and self in self._magazine._articles:
            self._magazine._articles.remove(self)
        self._magazine = new_magazine
        new_magazine._articles.append(self)

    def __repr__(self):
        return f"<Article title='{self._title}' author='{self._author.name}' magazine='{self._magazine.name}'>"
