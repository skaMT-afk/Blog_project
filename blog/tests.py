from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Post


class PostCreationTests(TestCase):
    def test_guests_are_redirected_to_login(self):
        url = reverse('blog:post_create')
        login_url = reverse('login')
        self.assertRedirects(self.client.get(url), f'{login_url}?next={url}')
        response = self.client.post(url, {'title': 'Guest', 'body': 'Text'})
        self.assertRedirects(response, f'{login_url}?next={url}')
        self.assertFalse(Post.objects.exists())

    def test_authenticated_user_can_publish_with_tags(self):
        author = get_user_model().objects.create_user(username='author')
        self.client.force_login(author)
        response = self.client.post(reverse('blog:post_create'), {
            'title': 'Привет',
            'body': 'Первый пост',
            'tags': 'Django, "Web development"',
        })
        post = Post.published.get(author=author)
        self.assertRedirects(response, post.get_absolute_url())
        self.assertCountEqual(post.tags.names(), ['Django', 'Web development'])
        tag = post.tags.get(name='Django')
        tag_url = reverse('blog:post_list_by_tag', args=[tag.slug])
        self.assertContains(self.client.get(tag_url), post.title)

    def test_search_and_sitemap_hide_drafts(self):
        author = get_user_model().objects.create_user(username='author')
        public_post = Post.objects.create(
            author=author, title='Django tutorial', slug='public',
            body='Text', status=Post.Status.PUBLISHED,
        )
        draft = Post.objects.create(
            author=author, title='Django draft', slug='draft', body='Text',
        )
        search = self.client.get(reverse('blog:post_search'), {'query': 'Django'})
        self.assertContains(search, public_post.title)
        self.assertNotContains(search, draft.title)
        sitemap = self.client.get('/sitemap.xml')
        self.assertContains(sitemap, public_post.get_absolute_url())
        self.assertNotContains(sitemap, draft.get_absolute_url())
