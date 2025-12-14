class Solution:

    def compress(self, chars: list[str]) -> int:

        chars.append("x")  # HACKY!
        character = chars[0]
        count = 1
        write_ptr = 0

        for i in range(1, len(chars)):

            if chars[i] == character:
                count += 1
            else:
                if count > 1:
                    chars[write_ptr] = character
                    count_data = list(str(count))
                    for j in range(len(count_data)):
                        chars[write_ptr+1+j] = count_data[j]

                    # Prep
                    write_ptr = write_ptr + 1 + len(count_data)

                else:
                    chars[write_ptr] = character
                    write_ptr = write_ptr + 1

                character = chars[i]
                count = 1

        return write_ptr
