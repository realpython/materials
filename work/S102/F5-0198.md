import graphene
from blog import models
from django.contrib.auth import get_user_model
from graphene_django import DjangoObjectType


class UserType(DjangoObjectType):
    class Meta:
        model = get_user_model()


class AuthorType(DjangoObjectType):
    class Meta:
        model = models.Profile


class PostType(DjangoObjectType):
    class Meta:
        model = models.Post


class TagType(DjangoObjectType):
    class Meta:
        model = models.Tag


def _post_queryset():
    """Preload tags and author on Post queries to avoid N+1 lookups."""
    return (
        models.Post.objects.prefetch_related("tags").select_related("author")
    )


class Query(graphene.ObjectType):
    all_posts = graphene.List(PostType)
    author_by_username = graphene.Field(AuthorType, username=graphene.String())
    post_by_slug = graphene.Field(PostType, slug=graphene.String())
    posts_by_author = graphene.List(PostType, username=graphene.String())
    posts_by_tag = graphene.List(PostType, tag=graphene.String())

    def resolve_all_posts(root, info):
        return _post_queryset().all()

    def resolve_author_by_username(root, info, username):
        return models.Profile.objects.select_related("user").get(
            user__username=username
        )

    def resolve_post_by_slug(root, info, slug):
        return _post_queryset().get(slug=slug)

    def resolve_posts_by_author(root, info, username):
        return _post_queryset().filter(author__user__username=username)

    def resolve_posts_by_tag(root, info, tag):
        return _post_queryset().filter(tags__name__iexact=tag)


schema = graphene.Schema(query=Query)
