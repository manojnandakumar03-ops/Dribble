from django.shortcuts import render

def home(request):
    shots = [
        {
            "title": "Creative workspace",
            "designer": "Maya Studio",
            "likes": "2.4k",
            "category": "Branding",
            "image": "https://images.unsplash.com/photo-1558655146-9f40138edfeb?auto=format&fit=crop&w=900&q=85",
            "tone": "peach",
        },
        {
            "title": "Fintech mobile app",
            "designer": "Pixel & Co.",
            "likes": "1.8k",
            "category": "Product design",
            "image": "https://images.unsplash.com/photo-1551650975-87deedd944c3?auto=format&fit=crop&w=900&q=85",
            "tone": "blue",
        },
        {
            "title": "Colorful identity",
            "designer": "Studio North",
            "likes": "986",
            "category": "Illustration",
            "image": "https://images.unsplash.com/photo-1541701494587-cb58502866ab?auto=format&fit=crop&w=900&q=85",
            "tone": "purple",
        },
        {
            "title": "Minimal product page",
            "designer": "Olivia Design",
            "likes": "3.1k",
            "category": "Web design",
            "image": "https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=900&q=85",
            "tone": "green",
        },
        {
            "title": "Abstract shapes",
            "designer": "Form & Function",
            "likes": "754",
            "category": "Graphic design",
            "image": "https://images.unsplash.com/photo-1550854482-5fda6a6e0f3b?auto=format&fit=crop&w=900&q=85",
            "tone": "yellow",
        },
        {
            "title": "Digital experience",
            "designer": "Crafted Lab",
            "likes": "1.2k",
            "category": "UI/UX",
            "image": "https://images.unsplash.com/photo-1559028006-448665bd7c7f?auto=format&fit=crop&w=900&q=85",
            "tone": "pink",
        },
        {
            "title": "Modern dashboard",
            "designer": "Ari Creative",
            "likes": "2.0k",
            "category": "Product design",
            "image": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=900&q=85",
            "tone": "blue",
        },
        {
            "title": "Type in motion",
            "designer": "Goodtype",
            "likes": "1.5k",
            "category": "Typography",
            "image": "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&w=900&q=85",
            "tone": "peach",
        },
    ]
    query = request.GET.get("q", "").strip()
    if query:
        shots = [
            shot for shot in shots
            if query.lower() in shot["title"].lower()
            or query.lower() in shot["category"].lower()
            or query.lower() in shot["designer"].lower()
        ]
    return render(request, "dribble/home.html", {"shots": shots, "query": query})
