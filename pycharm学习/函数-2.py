# def city_country(city, country):
#     print(city, country)
#
#
# city_country('武汉', '中国')
# city_country('北京', '中国')
# city_country('上海', '中国')

def make_album(artist, album_title, songs_count=None):
    album_dict = {'artist': artist, 'album_title': album_title}
    if songs_count:
        album_dict['songs_count'] = songs_count
    return album_dict


while True:
    print("\n请输入专辑信息（输入quit'退出）")
    artist = input("歌手姓名：")
    if artist == 'quit':
        break

    album_title = input("专辑名称：")
    if album_title == 'quit':
        break

    songs_count = input("歌曲数量（可选，直接回车跳过）：")
    if songs_count == 'quit':
        break
    elif songs_count:  # 如果用户输入了歌曲数
        album_info = make_album(artist, album_title, int(songs_count))
    else:  # 用户没有输入歌曲数
        album_info = make_album(artist, album_title)

    print(album_info)





