---
title: "This Is What Separates Vibe Coders From Real Coders"
channel: "Cloud X Berry"
video_id: "XvziDv-rFxU"
url: "https://www.youtube.com/watch?v=XvziDv-rFxU"
upload_date: "2026-09-07"
duration: "7:46"
captions: "youtube-automatic"
track: "en-orig"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# This Is What Separates Vibe Coders From Real Coders

[00:00] Here are two algorithms. Let me call them algorithm one and algorithm two. Same problem. Both of them correct. On my laptop, algorithm one takes two seconds. Algorithm two takes five. So, algorithm one is better. Now, on a different machine, algorithm one takes four seconds. Algorithm two takes three. Now, algorithm two is better. Nothing about algorithm one and algorithm two changed. Only the machine changed. So, here is the question this whole video answers. How do we compare two algorithms without the answer depending

[00:31] on whose computer we happen to run them on? That is what Big O is for. And we are going to derive it, not memorize it. Now, this is the general situation. One problem, many algorithms, all of them correct, not all of them equally good. And what we just saw is that timing them does not work. Because when we time a program, we are measuring two things at once. The algorithm and the machine it happened to run on. And we don't want to measure the machine. We want to measure the algorithm. So, let us stop timing. Let us count instead. But before we

[01:02] count anything, we have to agree on what we are counting. Let us say that each of these is one step. An assignment, a comparison, an arithmetic operation, and reading one element out of an array. That is our counting model. Remember it because it matters in a minute. Here is algorithm one. It adds up all the numbers in an array of size n. Now, we are going to count how many steps it performs, not how long it takes. How many steps? That is the difference. Total equals zero. That is one assignment, one step.

[01:34] The loop checks its condition. That is n plus one comparisons. It increments I n times. Inside the loop, three things happen. It reads an array element, it adds, and it assigns the result back into total. So, three steps n times, and return. One. Add all of that up, and you get 5n plus 3. Now, here is the part that most explanations skip. That five is not a fact about the algorithm. It is a fact about how we chose to count. If you decided that reading an array element is

[02:05] free, you would get 4n + 3 instead. If you counted the loop bookkeeping differently, you might get 6n + 2. So, you and I would disagree about that number. But, look at what we would not disagree about. You would get something times n. I would get something times n. Everybody gets something times n. The constant depends on the counting model. The n does not. Hold on to that. In a few minutes, it becomes the whole point. Here is algorithm two. For every pair of numbers, it checks whether that pair adds up to a target.

[02:38] Notice it can stop early the moment it finds a pair. So, let us count the worst case where the pair is not there at all and it has to check everything. Count it with the same model and you get 6n² + 3n + 2. Now, let us compare algorithm one and algorithm two. When n is one, algorithm one is eight steps. Algorithm two is 11 steps. Basically the same. You would never notice the difference. When n is 10, algorithm one is 53. Algorithm two

[03:08] is 632. When n is 1,000, algorithm one is about 5,000. Algorithm two is about 6 million. Same two algorithms. At n equal to one, there is essentially no difference between them. At n equal to 1,000, one of them does more than a thousand times the work of the other. So, the interesting thing is not the number. The interesting thing is how fast the number grows. Now, watch what happens to each piece of 5n + 3. Suppose I buy a machine that is four times faster. Algorithm one still

[03:40] performs 5n + 3 steps, but each step costs a quarter as much. So, effectively, I am down to about n. The five changed. The n did not. Now, suppose instead I throw away algorithm two and use algorithm one, n squared becomes n. There is no machine on Earth that does that for you. So, we have two separate things here. Hardware moves the constant. The algorithm moves the shape. And the constant is the part that changes when you change machines.

[04:10] It is also, as we just saw, the part that changes when you change how you count. Which means the constant is exactly the part we should not care about. We keep the shape. We throw the rest away. So, let us take 5n + 3 and delete everything that is not the shape. Drop the + 3. Why? Because the moment n is large, three stops mattering. Drop the five. And now we have two reasons for this one.

[04:40] It is hardware. And it is also just our counting model. What is left is n. Now, take 6n squared + 3n + 2. Drop the two at the end. Same reason. Drop the 3n. And here is why. When n is large, n squared is so much bigger than 3n that 3n is noise. At n equal to 1,000, n squared is 1 million and 3n is 3,000. It is nothing. Drop the six. Hardware and counting model again. What is left is n squared. And now, we

[05:12] give this a name. We write the first one as big O of n and the second one as big O of n squared. Now, let me be careful here because this is where a lot of explanations get sloppy. What we just did was a procedure. Take the step count, throw away the constants and the smaller terms, keep the dominant one. Big O itself is slightly different. Big O is an upper bound on growth, so 5n + 3 is big O of n. But 5n + 3 is also big O of n squared. That is a true statement. n squared really is an upper bound on

[05:44] it. It is just a useless one. So, when we an algorithm is big O of N, what we mean is that N is the tightest simple bound we can put on it. Big O is not seconds. It is not an exact step count. It is a bound on a shape. Now, three things big O will not tell you. Number one, it does not tell you which algorithm is faster. It tells you which one grows slower. Those are different claims. Go back to N equal to one. Algorithm one was eight steps and algorithm two was 11. The big O of N

[06:15] algorithm had essentially no advantage at all, and that is general. There is always some input size below which the worse algorithm actually wins. So, if your N is always 20, big O may be answering a question you do not have. Number two, big O gives you an upper bound on some function. It does not, by itself, tell you which function. That distinction is worth holding on to. When people say an algorithm is big O of N, they are almost always bounding the worst case, but that is a convention. It is not part of the definition. Take

[06:47] linear search. It's worst case is big O of N, but if the element you want happens to be sitting first, it finds it immediately. It's best case is big O of one. Both statements are correct. So, when you read big O of something, ask which case they meant. Usually the worst, not always. Number three, it hides the constant. And sometimes the constant is very large. Two big O of N algorithms can easily differ by 50 times in real execution.

[07:18] Big O will call those two identical. So, use it for what it is for. Big O answers one question and answers it well. When the input gets big, how does the work grow? That is a very useful question. It is just not the only question. So, next time you look at a piece of code, do not ask how long it takes. Decide what you are counting, count it, then throw away everything that does not grow. Whatever is left, that is your big odd.
