import discogs_client
from django.http import HttpResponse
from django.shortcuts import render
from django.template import loader

from mainsite.collection_pulls import get_collection_page, get_release_name, get_user_collection, get_user_data


def index(request):
    return HttpResponse("Hello this is an app test.")

def about(request):
    return render(request, "index.html")

#initializes the collection view, default user is me but want to expand this so other people can use it.
def gather_collection(request, username="alejandroid"):
    msg = "Welcome to {}'s collection".format(username)
    user = get_user_data(username)
    releases_owned = get_user_collection(user)
    print(releases_owned.pages)
    num_pages = releases_owned.pages
    release_data = []
    for page_num in range(0, 3):
        records = get_collection_page(releases_owned, page_num)
        for record in records:
            record.data['basic_name'] = get_release_name(record)
            if record not in release_data:
                release_data.append(record)
    template_data = {
        'releases':release_data,
        'username': username,
                     }
    return render(request, "collection.html",template_data )

