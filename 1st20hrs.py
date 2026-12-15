

def main():
    first_hrs()



def first_hrs():
    

    #  sum of n elems in list
    # total(nums): return the sum.
    # total([1,2,3]) → 6
    

    def total(nums):
        sum = 0

        for i in range(len(nums)):
            sum += nums[i]

        return sum
    
    # print(total([1,2,3,4,5,6]))

    # --------------------------------
    # biggest(nums): return the largest number.
    # biggest([4,9,2]) → 9

    def biggest(nums):

        big = nums[0]

        for i in range(len(nums)):
            if big < nums[i]:
                big = nums[i]

        return big 

    # print(biggest([4,9,2]))

    # --------------------------------
    # reverse_str(s): return the string reversed.
    # reverse_str("pink") → "knip"

    def  reverse_str(s):

        input_str = s

        result = ""

        for i in range(1, len(input_str) + 1):
            result += input_str[-i]

        return result

    # print(reverse_str("pink"))


    # --------------------------------
    # count_letter(s, ch): count how often ch appears.
    # count_letter("banana","a") → 3

    def count_letter(s, ch):

        input_str = s

        count = 0

        for i in range(len(input_str)):
            if ch == input_str[i]:
                count += 1

        return f"{ch}: {count}"

    # print(count_letter("banana","a"))

    # --------------------------------
    # count_vowels(s): count a, e, i, o, u.
    # count_vowels("python") → 1

    def count_vowels(s):

        input_str = s

        # input_char = ["a","e","i","o","u"]

        # count = {} not needed here
        count = 0

        for i in range(len(input_str)):
            # if input_str[i] in input_char:
            if input_str[i] in "aeiou":
                count += 1

        return count

    # print(count_vowels("python"))

    # --------------------------------
    # first_last(lst): return [first, last].
    # first_last([5,6,7]) → [5,7]

    def first_last(n):

        return [n[0], n[len(n) - 1]]
        # can have used n[-1]

    # print(first_last([5,6,7]))


    # --------------------------------
    # last_n(lst, n): return the last n items using slicing.
    # last_n([1,2,3,4], 2) → [3,4]

    def last_n(lst, n):

        # start = lst.index(n)
        start = len(lst) - n

        result = []

        for i in range(start, len(lst)):
            result.append(lst[i])

        return result

    # print(last_n([1,2,3,4], 2))


    # --------------------------------
    # is_palindrome(s): return True or False.
    # is_palindrome("level") → True
    def is_palindrome(s: str):

        input_str =  s

        # reverse_str = input_str[::-1]
        reverse_str = ""

        for i in range(1, len(input_str) + 1):
            reverse_str += input_str[-i]

        if input_str == reverse_str :
            return True
        else:
            return False

    # print(is_palindrome("smile"))


    # --------------------------------
    # evens(nums): return only the even numbers.
    # evens([1,2,3,4]) → [2,4]

    def evens(nums):

        evens = []

        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                evens.append(nums[i])

        return evens

    # print(evens([1,2,3,4]))

    # --------------------------------
    # freq(s): return a dict of letter counts.
    # freq("aab") → {"a":2,"b":1}

    def freq(s):

        input_str = s

        count = {}

        for character in range(len(input_str)):

            if input_str[character] in count:
                count[input_str[character]] += 1
            else:
                count[input_str[character]] = 1


        return count

    print(freq("aab"))
    




if __name__ == "__main__":
    main()