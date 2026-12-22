# סרטון התהליך: חצי גולמי וחצי ערוך, אותו משפט
ffmpeg -v error -y -ss 20.65 -t 6.6 -i "/mnt/user-data/uploads/Downloads/סרטון עורכים ומעצבים.mp4" -ss 20.55 -t 6.6 -i v/w2.mp4 -filter_complex "[0:v]crop=iw*.87:ih*.87,scale=360:640,setsar=1,fps=30[a];[1:v]scale=360:640,setsar=1,fps=30[b];[a][b]hstack" -an -c:v libx264 -crf 24 -preset veryfast -pix_fmt yuv420p -movflags +faststart test/v/fl.mp4
ffmpeg -v error -y -ss 3.2 -i test/v/fl.mp4 -frames:v 1 -q:v 4 test/img/fl.jpg
