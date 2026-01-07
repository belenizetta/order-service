class UserViewSet(viewsets.ModelViewSet):
   ...
    def get_queryset(self):
        return User.objects.filter(is_active=True)