# ReelGrabber 🚀

**Grab ALL Instagram Reels in 1 Command – Firefox Local, No Login**

$ reelgrab leoballar --collect
$ reelgrab leoballar --download

## 🎯 Features Exhaustives (Priorités)

### PRIORITÉ 1 : MVP FREE (4h code)
1. `reelgrab leoballar --collect` → `data/leoballar/reels.json`
2. `reelgrab leoballar --download` → `videos/leoballar/*.mp4`
3. Multi-créateurs `creators.yaml`
4. Anti-doublons shortcode
5. Firefox local sessions

### PRIORITÉ 2 : Value FREE
6. `--update` nouveaux seulement
7. `--export csv` Excel liens
8. `--last 20` / `--first 20`

### PRIORITÉ 3 : PREMIUM €19
9. Titres parfaits (caption)
10. Playlists FFmpeg
11. Illimité multi-créateurs
12. 99+ reels

## FREE vs PRO
| Feature | FREE | PRO €19 |
|---------|------|---------|
| Reels max | 50 | Illimité |
| Update | ❌ | ✅ |
| Titres | ❌ | ✅ |
| Playlists | ❌ | ✅ |

## 📦 Setup
```bash
git clone https://github.com/acelest/ReelGrabber
cd ReelGrabber
pip install -r requirements.txt
playwright install firefox
./reelgrabber leoballar --collect
```
