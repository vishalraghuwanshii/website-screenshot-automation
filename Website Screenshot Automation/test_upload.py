from uploader import R2Uploader

uploader = R2Uploader()

url = uploader.upload("screenshots/openai_com.png")

print("Upload Successful!")
print(url)