# from django.urls import path
# from contacts import views
# # from .views import front_page
# # from .views import add_contact
# # from .views import search_contact
# # from .views import edit_contact
# # from .views import delete_contact

# urlpatterns = [
#     # path("[url address], [function], [name???]")
#         # The name allows the URL pattern to be referenced by name in other areas of the program (such as in templates or redirects)

#     path("contact/", views.front_page, name="front_page"),        # Base page

#     path("add/", views.add_contact, name="add_contact"),  # Add contact page

#     path("search/", views.search_contact, name="search_contact"),

#     path("edit_contact/<int:contact_id>/<int:page_number>", views.edit_contact, name="edit_contact"),

#     path("delete_contact/<int:contact_id>/<int:page_number>", views.delete_contact, name="delete_contact"),
# ]

from django.urls import path
from . import views # Use a relative import

urlpatterns = [
    # This will now match http://.../contacts/
    path("", views.front_page, name="front_page"), 
    
    # This will now match http://.../contacts/add/
    path("add/", views.add_contact, name="add_contact"),
    
    # This will now match http://.../contacts/search/
    path("search/", views.search_contact, name="search_contact"),
    
    path("edit_contact/<int:contact_id>/<int:page_number>/", views.edit_contact, name="edit_contact"),
    path("delete_contact/<int:contact_id>/<int:page_number>/", views.delete_contact, name="delete_contact"),
]
    
