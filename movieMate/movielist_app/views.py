# from django.shortcuts import render
# from django.http import JsonResponse


# from movielist_app.models import Movie

# # Create your views here.

# def movie_list(request):
#     movies=Movie.objects.all()
#     data = {
#         'movie': list(movies.values())
#     }

#     return JsonResponse(data)

# def movie_details(request, pk):
#     movie = Movie.objects.get(pk=pk)
#     data = {
#         'name': movie.name,
#         'description': movie.description,
#         'active': movie.active,
#     }

#     return JsonResponse(data)