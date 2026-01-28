import instaloader
import statistics

# ----------------------------
# CONFIG
# ----------------------------
USERNAMES = [
    "vanitycosmeticsurgery",
    "cliniccenter",
    "cosmeticaclinic",
    "cosmedicaclinic",
    "catchlifeaesthetic",
    "aytclinics",
    "dr.afetoncel",
    "surgerytr",
    "drfi.clinic",
    "timetravelaesthetic",
    "medicalpark",
    "jfsclinic",
    "dryucelsarialtin",
    "gugu.clinic",
    "imedmedicalistanbul",
    "op_dr_suleyman_koken",
    "newmehealthclinic",
    "yucelenhospitals",
    "flypearlagency",
    "klinikeurope",
    "elitemedclinictr",
    "hcintclinic",
    "healingtourantalya",
    "luxury.hairtransplant",
    "inmeditamedical",
    "hn.clinic",
    "elifdincarslanpoliklinigi",
    "fbmestetikmerkezi",
    "safranaesthetics"
]
# You will replace these with your own usernames.


# ----------------------------
# FUNCTION TO SCRAPE A PROFILE
# ----------------------------

def scrape_profile(username):
    L = instaloader.Instaloader()

    try:
        profile = instaloader.Profile.from_username(L.context, username)
    except:
        print(f"\n❌ Could not load profile: {username}")
        return None

    print(f"\n==============================")
    print(f"📌 DATA FOR @{username}")
    print("==============================")

    # BASIC INFO
    followers = profile.followers
    posts = profile.mediacount
    bio = profile.biography
    external_url = profile.external_url

    print(f"Followers: {followers}")
    print(f"Total Posts: {posts}")
    print(f"Bio: {bio}")
    print(f"External URL: {external_url}")

    # ----------------------------
    # SCRAPING POST DATA
    # ----------------------------
    likes_list = []
    comments_list = []
    reel_views_list = []

    print("\n🔍 Fetching recent posts...")

    for post in profile.get_posts():
        if len(likes_list) >= 10:
            break

        # Likes & comments
        likes_list.append(post.likes)
        comments_list.append(post.comments)

        # Reel views (if post is a reel)
        if post.is_video:
            if post.video_view_count:
                reel_views_list.append(post.video_view_count)

    # ----------------------------
    # PROCESSING DATA
    # ----------------------------

    avg_likes = round(statistics.mean(likes_list), 2) if likes_list else 0
    avg_comments = round(statistics.mean(comments_list), 2) if comments_list else 0
    avg_reel_views = round(statistics.mean(reel_views_list), 2) if reel_views_list else 0

    # Engagement Rate = (Avg Likes + Avg Comments) / Followers * 100
    engagement_rate = (
        round(((avg_likes + avg_comments)/followers) * 100, 2) 
        if followers > 0 
        else 0
    )

    # ----------------------------
    # PRINT RESULTS
    # ----------------------------

    print("\n📊 RESULTS")
    print("--------------------------------")
    print(f"Average Likes: {avg_likes}")
    print(f"Average Comments: {avg_comments}")
    print(f"Engagement Rate: {engagement_rate}%")
    print(f"Average Reel Views (recent): {avg_reel_views}")
    print("--------------------------------")


# ----------------------------
# RUN SCRAPER FOR EACH USERNAME
# ----------------------------

for user in USERNAMES:
    scrape_profile(user)