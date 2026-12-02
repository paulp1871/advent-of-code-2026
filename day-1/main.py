import os
import requests
from dotenv import load_dotenv

def get_most_frequent(frequencies: list[list[int]], k: int) -> int:
    productAnswer = 1

    for i in range(len(frequencies) - 1, 0, -1):
        if k == 0:
            break
        
        for j in range(len(frequencies[i])):
            if k == 0:
                break
            
            productAnswer *= frequencies[i][j]
            k -= 1
    
    return productAnswer

def get_least_frequent(frequencies: list[list[int]], k: int) -> int:
    productAnswer = 1

    for i in range(1, len(frequencies) - 1):
        if k == 0:
            break
        
        for j in range(len(frequencies[i])):
            if k == 0:
                break
            
            productAnswer *= frequencies[i][j]
            k -= 1
    
    return productAnswer

def main():
    load_dotenv()
    sessionCookie = os.getenv("SESSION_COOKIE")

    day1Input = requests.get(
        "https://adventofcode.com/2026/day/1/input",
        cookies={
            "session" : sessionCookie
        }
    ).text

    numbers = []

    currNumber = ""
    for s in day1Input:
        if s == "\n":
            numbers.append(int(currNumber))
            currNumber = ""
            continue
        
        currNumber += s
    
    frequencies = [[] for i in range(len(numbers) + 1)]
    numbersFreq = {}

    for n in numbers:
        numbersFreq[n] = numbersFreq.get(n, 0) + 1
    
    for number, freq in numbersFreq.items():
        frequencies[freq].append(number)
    
    print(get_most_frequent(frequencies, 3))
    print(get_least_frequent(frequencies, 3))


if __name__ == "__main__":
    main()
