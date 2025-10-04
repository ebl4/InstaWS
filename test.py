
import instaloader
import os
import time
from dotenv import load_dotenv

def buscar_perfil_instagram(user):
    L = instaloader.Instaloader()
    try:
        profile = instaloader.Profile.from_username(L.context, user)
        print(f"Nome: {profile.full_name}")
        print(f"Bio: {profile.biography}")
        print(f"Seguidores: {profile.followers}")
        print(f"Seguindo: {profile.followees}")
        print(f"Posts: {profile.mediacount}")
    except Exception as e:
        print(f"Erro ao buscar perfil: {e}")

# Exemplo de uso:

buscar_perfil_instagram('lima.beds')

# Função para mostrar perfis que você segue mas não te seguem de volta
def unfollowers(user, passw):
    il = instaloader.Instaloader()
    session_file = f"{user}.session"
    try:
        # Tenta carregar sessão salva
        if os.path.exists(session_file):
            il.load_session_from_file(user, session_file)
        else:
            il.login(user, passw)
            il.save_session_to_file(session_file)
        profile = instaloader.Profile.from_username(il.context, user)
        print("Obtendo seguidores...")
        followers = set()
        for follower in profile.get_followers():
            followers.add(follower.username)
            time.sleep(3)  # Delay para evitar bloqueio
        print("Obtendo seguindo...")
        following = set()
        for followee in profile.get_followees():
            following.add(followee.username)
            time.sleep(3)  # Delay para evitar bloqueio
        unfollowers = following - followers
        print(f"\nPerfis que você segue mas não te seguem de volta:")
        for unfollower in sorted(unfollowers):
            print(unfollower)
        print(f"Total: {len(unfollowers)}")
    except Exception as e:
        print(f"Erro ao buscar unfollowers: {e}")

def get_credentials():
    try:
        load_dotenv()
        user = os.getenv('IG_USER')
        passw = os.getenv('IG_PASS')
        return user, passw
    except Exception as e:
        print(f"Erro ao realizar o login: {e}")

user, passw = get_credentials()
#unfollowers(user, passw)