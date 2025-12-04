import json

def load_data():
    try:
        with open('youtube.txt', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []  # Return an empty list if file not found

def save_data_helper(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos, file)

def list_all_videos(videos):
    print("\n")
    print("*" * 50)
    for index, video in enumerate(videos, start=1):
       print(f"{index}. Video Title: {video['name']} , Duration: {video['time']}")
    print("\n")
    print("*" * 50)   
       
def add_new_video(videos): 
   name= input("Enter video name: ")
   time= input("Enter video time: ")
   videos.append({"name": name, "time": time})
   save_data_helper(videos)

def update_video_details(videos):
    list_all_videos(videos)
    index = int(input("Enter the number of the video number you want to update: "))
    if 1 <= index <= len(videos):
        name= input("Enter new video name: ")
        time= input("Enter new video time: ")
        videos[index - 1] = {"name": name, "time": time}
        save_data_helper(videos)    
    else:
        print("Invalid video number.")  

def delete_video(videos):
    list_all_videos(videos)
    index = int(input("Enter the number of the video you want to delete: "))   
    if 1 <= index <= len(videos):
        del(videos[index - 1])
        save_data_helper(videos)
    else:
        print("Invalid video number.")     

def main():
    
    videos =load_data()  # Assume this function loads existing video data
    while True:
        print("\n Welcome to the YouTube Manager| Choose Your Action:")
        print("1. List all your videos")
        print("2. Add a new video")
        print("3. Update video details")
        print("4. Delete a video")
        print("5. Exit the app")
        #print(videos)
        
        choice = input("\nEnter your choice (1-5): ")
        
        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_new_video(videos)
            case '3':
                update_video_details(videos)
            case '4':
                delete_video(videos) 
            case '5':
                break
            case _:
                print("Invalid choice. Please select a valid option.")  
                    
if __name__ == main() == '__main__':
    main()
                            