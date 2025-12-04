from django.shortcuts import render
from MusicProject.utils import handle_session
from MusicProject.db import SessionLocal


@handle_session(SessionLocal())
def index(request):
    return render(request, template_name='common/index.html')


@handle_session(SessionLocal())
def create_album(request):
    return render(request, template_name='albums/create-album.html')


@handle_session(SessionLocal())
def details_album(request, id):
    return render(request, template_name='albums/album-details.html')


@handle_session(SessionLocal())
def edit_album(request, id):
    return render(request, template_name='albums/edit-album.html')


@handle_session(SessionLocal())
def delete_album(request, id):
    return render(request, template_name='albums/delete-album.html')


@handle_session(SessionLocal())
def create_song(request):
    return render(request, template_name='songs/create-song.html')
