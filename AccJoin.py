import time, requests, pathlib, urllib.parse, os, threading

currentpath = str(pathlib.Path(__file__).parent.absolute())


def startroblox(PlaceID: int, JobID: str, Cookie: str):
    print("checking latest version of ROBLOX... ", end="")

    version = requests.get("http://setup.roblox.com/version.txt").content.decode("ascii")
    path = os.getenv("LOCALAPPDATA") + "\\Roblox\\Versions\\" + version

    print("done! (" + version + ")")

    if not os.path.exists(path):
        print("updating ROBLOX, please wait... ", end="")

        bootstrapper = requests.get("http://setup.roblox.com/RobloxPlayerLauncher.exe")
        open(currentpath + "\\RobloxPlayerLauncher.exe", "wb").write(bootstrapper.content)
        os.system('"' + currentpath + '\\RobloxPlayerLauncher.exe" -install')

        print("done!")

    print("fetching CSRF token... ", end="")

    req = requests.post(
        "https://auth.roblox.com/v1/authentication-ticket",
        headers={"Cookie": ".ROBLOSECURITY=" + Cookie}
    )

    csrf = req.headers['x-csrf-token']
    print("done!")

    print("fetching authentication ticket... ", end="")

    req = requests.post(
        "https://auth.roblox.com/v1/authentication-ticket",
        headers=
        {
            "Cookie": ".ROBLOSECURITY=" + Cookie,
            "Origin": "https://www.roblox.com",
            "Referer": "https://www.roblox.com/",
            "X-CSRF-TOKEN": csrf
        }
    )

    ticket = req.headers['rbx-authentication-ticket']
    print("done!")

    print("\nstarting ROBLOX... ")

    timestamp = '{0:.0f}'.format(round(time.time() * 1000))
    url = urllib.parse.quote(
        #"https://assetgame.roblox.com/game/PlaceLauncher.ashx?request=RequestPrivateGame&browserTrackerId=147062882894&placeId=142823291&accessCode=700a7d2c-2c91-48c3-86fd-a5e75d03569d&linkCode=77685428874983661291575613020671 browsertrackerid:147062882894 robloxLocale:en_us gameLocale:en_us channel: LaunchExp:InApp"
        f'https://assetgame.roblox.com/game/PlaceLauncher.ashx?request=RequestGame{"Job"}&browserTrackerId=147062882894&placeId={PlaceID}{"&gameId=" + JobID}&isPlayTogetherGame=false+browsertrackerid:147062882894+robloxLocale:en_us+gameLocale:en_us+channel:'
    )

    os.startfile(f"roblox-player:1+launchmode:play+gameinfo:{ticket}+launchtime:{timestamp}+placelauncherurl:{url}")

    time.sleep(5)


config = {
    "Cookies": [
        "_|WARNING:-DO-NOT-SHARE-THIS.--Sharing-this-will-allow-someone-to-log-in-as-you-and-to-steal-your-ROBUX-and-items.|_CAEQAhoGCAIQBBgBIhwKBGR1aWQSFDE0MzQ0OTE4MjAzMTI1NjYwNjUwIhMKBXVuYW1lEgplYXJidWRzXzU5IhIKA3VpZBILMTE4MDQ0NzEwMjkoAw.ZxuuicBQ3c3n0t1cUs2EXpsQXg4EZ0qcfmA4l1ciyuUwwOgPu8bk4XjceQov-CtX80sCXbF9tsqgX7UAMsyCeZUzLSp9ZuPy_p4oH2rupU2VtI0dwExOzUXrV5oYyyzT8ght5GmnP8muvlqFsb5OVOp1TZ3C4Ywsc2zfzH_5JA46xZUJOWEpzvubNk9IAF2UlK0ahrm7T6k1zfVjjNFNXkNx9MWVi8D3P7skr_ELp0DN--cNgPISm2XKRf8A32eUc-_P1JC3hiX4gZh9MfjyHKTCxkJVKJblbk6BCMys1nisgtkkyXglZZP_04gxeGGdnSRYAzj-OoDnBgkmZTy3RtJ3HxX-oU35bpFtzD6mQVIDLFkQrX3IGlzBU_eXMq6pf4DFgaE6I9UQhFC9TmQ2agEscU_j-NxJ_KaeYEKQETDD2yxtuvWpiTBUAtmUlOQszsQb6aJwzGtfSCK38rIpS3DJh7eioYQDe1Z4iaWyEFq7X9wTXyOnEIZUDFDz_CBVymKaqF2glEtsbZbqeVSJE4MhDofhrMYKNay2C272SZuPWd4brq-o6qT6Z-PFRk2twAfUv2EKAKj7KES9gnz3VR5ZpRX-0nt5jBU1hZ-vfjl9VLgaa63r0kcyNSGC1SwFIgi50YKtuJYiOvNHGC0aLYz4ppNOGjcJOr8uKZWOJl1adN4Rn31_Iw4IYzyTGKO0tROv0BJBkFgwa4iOAxHsWtpGJcKzBwEpGjfM_WvCJAkw1Ala7VZnUUrHziHH9zDVZonyjIPA_OWl-PG7u-RQEWAVviLuLQc0M6xZoSRXQE3HiC9PlReXoWoMMF_aIZIo4cMyjOMncmSGkyn329m1kUcoisY3JvvsOG3QgvkHjqlN0Z8YP6DL7ZWVNTFnJPSNkMxzN80YhOpMv75GznR_3DUjFAMoKbat70hSHvgAv2Q.Jt1UO-f1xjpxSwiRk0xLo6RWse0"
    ]
}

""" 
I recommend using this browser extension:

    https://chrome.google.com/webstore/detail/roblox-multi-accounts/cmeicimcdhgohgjmpmcdpakjjdohhocg
    

You could use the cookies for 

for Cookie in config["Cookies"]:
    startroblox(PlaceID, JobID, Cookie)
    time.sleep(4)

"""

PlaceID, JobID = 11513432564, "eb075857-5214-4d15-a8db-a8ce496105c1"
Bots = 10
TimeBetween = 6 # Time to sleep after each join. (Seconds)

for i in range(Bots):
    Cookie = config["Cookies"][i]
    threading.Thread(target=startroblox, args=(PlaceID, JobID, Cookie)).start()
    time.sleep(TimeBetween)
