import discogs_client

##TODO: find how to sort releases by type
##  find way to alphabetize pull

def get_user_data(username="alejandroid"):
    d = discogs_client.Client('ExampleApplication/0.1')
    user = d.user(username)
    return user

def get_user_collection(user):
    #grabbing the first folder in the collection, assuming it is "All items"
    full_collection = user.collection_folders[0]
    releases_owned = full_collection.releases
    return releases_owned

def get_collection_page(releases, page):
    records = releases.page(page)
    return records

def get_release_name(release):
    title = release.data['basic_information']['title']
    artist = release.data['basic_information']['artists'][0]['name']
    return f"{artist} - {title} "

def show_releases(releases_list):
    pass