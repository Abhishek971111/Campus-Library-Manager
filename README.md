Campus Library Manager

1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

LibraryItem is an abstract class because it contains common details and methods that are used by Book, Magazine and DVD. We don't create objects of this class directly. The late_fee() method must be implemented by every child class. If we forget to define this method in the DVD class, Python will not allow us to create a DVD object and will raise a TypeError.

2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

If we try to access item.__available directly from outside the class, Python gives an AttributeError. This happens because the double underscore makes the variable private through a feature called name mangling. Instead, we use the is_available() method to check whether an item is available. This also helps keep the internal data protected.

3. What is the difference between LibraryItem.total_items and self.title?

LibraryItem.total_items is a class variable, which means it is shared by all objects created from the LibraryItem class and its child classes. It keeps track of the total number of library items. On the other hand, self.title belongs to an individual object, so every book, magazine or DVD can have its own title.