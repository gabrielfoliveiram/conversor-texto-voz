from gtts import gTTS

name = input("Digite o nome do arquivo de áudio (sem extensão): ")
text = input("Digite o texto a ser convertido em fala: ")
filename = name + ".mp3"

tts = gTTS(text=text, lang='pt')

tts.save(filename)

print(f"Arquivo de áudio '{filename}' gerado com sucesso!")