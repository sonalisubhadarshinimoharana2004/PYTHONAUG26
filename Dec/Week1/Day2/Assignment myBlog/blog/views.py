from django.shortcuts import render
from django.http import Http404


# Dummy Blog Data - Total 6 Blogs

blogs = [
    {
        'id': 1,
        'title': 'Introduction to Artificial Intelligence',
        'author': 'Sonali',
        'category': 'Technology',
        'date': '2026-12-10',
        'image': 'https://images.unsplash.com/photo-1677442136019-21780ecad995',
        'content': 'Artificial Intelligence is a technology that enables machines to perform tasks that normally require human intelligence. It is used in healthcare, education, business and many other fields.'
    },

    {
        'id': 2,
        'title': 'Learn Python Programming',
        'author': 'Rahul',
        'category': 'Programming',
        'date': '2026-12-09',
        'image': 'https://images.unsplash.com/photo-1526379095098-d400fd0bf935',
        'content': 'Python is a simple and powerful programming language. It is widely used in web development, automation, data science and artificial intelligence.'
    },

    {
        'id': 3,
        'title': 'Importance of Data Science',
        'author': 'Priya',
        'category': 'Data Science',
        'date': '2026-12-08',
        'image': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71',
        'content': 'Data Science is the process of collecting, analyzing and interpreting data. It helps organizations make better decisions using meaningful information.'
    },

    {
        'id': 4,
        'title': 'Web Development for Beginners',
        'author': 'Amit',
        'category': 'Web Development',
        'date': '2026-12-07',
        'image': 'https://images.unsplash.com/photo-1498050108023-c5249f4df085',
        'content': 'Web development is the process of creating websites. HTML, CSS and JavaScript are important technologies used to build modern websites.'
    },

    {
        'id': 5,
        'title': 'Machine Learning Basics',
        'author': 'Sneha',
        'category': 'Machine Learning',
        'date': '2026-12-06',
        'image': 'https://images.unsplash.com/photo-1485827404703-89b55fcc595e',
        'content': 'Machine Learning is a branch of AI that allows computers to learn from data and improve their performance.'
    },

    {
        'id': 6,
        'title': 'Future of Technology',
        'author': 'Rohan',
        'category': 'Technology',
        'date': '2026-12-05',
        'image': 'https://images.unsplash.com/photo-1518770660439-4636190af475',
        'content': 'Technology is changing the world rapidly. Artificial Intelligence, robotics, cloud computing and automation are shaping the future.'
    }
]


# Task 1: Home Page
# Display Latest Three Blogs

def home(request):

    latest_blogs = blogs[:3]

    return render(request, 'blog/home.html', {
        'blogs': latest_blogs
    })


# Task 2: Blog Listing Page
# Display All Six Blogs

def blog_list(request):

    return render(request, 'blog/blogs.html', {
        'blogs': blogs
    })


# Task 3: Blog Details Page
# Display Selected Blog Complete Information

def blog_details(request, blog_id):

    selected_blog = next(
        (blog for blog in blogs if blog['id'] == blog_id),
        None
    )

    if selected_blog is None:
        raise Http404("Blog not found")

    return render(request, 'blog/details.html', {
        'blog': selected_blog
    })