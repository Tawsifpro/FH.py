# Step 1: Create the file 'new.file_txt' with the provided text
text_content = """1. Orphaned and Rejected:
Naruto Uzumaki is an orphan who is feared and ostracized by his village due to the Nine-Tailed Fox spirit sealed inside him.
2. Dream of Recognition:
His primary goal is to become the Hokage, the leader of his village, to earn the respect and acknowledgement of everyone around him.
3. The "Never Give Up" Mantra:
Naruto is characterized by his relentless determination and his famous catchphrase, "Believe it!", embodying a spirit of perseverance even in the face of failure.
4. The Power of Friendship:
Despite his initial isolation, Naruto forms strong bonds with his teammates, particularly his rival Sasuke, and learns the importance of loyalty and standing by his friends.
5. Hard Work Over Talent:
He often contrasts with naturally gifted individuals, highlighting the theme that hard work and effort can overcome natural talent.
6. Bringing Back a Friend:
A central storyline involves Naruto's quest to bring back his friend Sasuke, who leaves the Hidden Leaf Village to seek greater power.
7. Lessons in Loss and Sacrifice:
The story is filled with instances of loss and sacrifice, which shape Naruto's growth and understanding of life.
8. The Philosophy of Light and Darkness:
A recurring philosophy in the series is that where there is light, there is also darkness, influencing the motivations and choices of both heroes and villains.
9. Learning from Antagonists:
Even the villains in the series often have understandable motivations for their actions, providing Naruto with opportunities to learn and grow.
10. Becoming the Hokage:
Through his dedication, the support of his friends, and his powerful abilities, Naruto eventually achieves his dream of becoming the Hokage."""
with open('new.file_txt', 'w') as file:
    file.write(text_content)

# Operation 2: Read and print the first 4 characters
file1 = open("new.file_txt", "r")
print(f"Reading 4 character only = {file1.read(4)}")
file1.close()

# Operation 3: Read and print the first line
file2 = open("new.file_txt", "r")
print(file2.readline())
file2.close()

# Operation 4: Loop through the file and print each line
file3 = open("new.file_txt", "r")
for x in file3:
    print(x)
file3.close()

# Operation 5: Read and print all lines as a list
file4 = open("new.file_txt", "r")
print(file4.readlines())
file4.close()

# Operation 6: Copy lines not starting with "Bangladesh" to updated_file.txt
file5 = open("new.file_txt", "r")
file6 = open("updated_file.txt", "w")
for line in file5.readlines():
    if not line.startswith("Bangladesh"):
        print(line)
        file6.write(line)
file5.close()
file6.close()

# Operation 7: Copy odd-numbered lines to fresh_file.txt
file7 = open("new.file_txt", "r")
file8 = open("fresh_file.txt", "w")
contents = file7.readlines()
for i in range(1, len(contents) + 1):
    if i % 2 == 1:
        file8.write(contents[i-1])
    else:
        pass
file7.close()
file8.close()