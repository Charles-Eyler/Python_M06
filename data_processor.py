from abc import abstractmethod, ABC
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.rank = 0
        self.rank_list: list[int] = []
        self.out_list: list[Any] = []

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        try:
            extract: tuple[int, str] = (self.rank_list.pop(0),
                                        self.out_list.pop(0))
            return extract
        except IndexError as e:
            print("\nThere is nothing (left) to extract:", e)
            return (-1, "ERROR")


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if data.__class__ == int:
            return True
        elif data.__class__ == float:
            return True
        elif data.__class__ == list:
            for num in data:
                if num.__class__ != int and num.__class__ != float:
                    return False
            return True
        return False

    def ingest(self, data: Any) -> None:
        if self.validate(data) is False:
            raise ValueError
            return
        if data.__class__ != list:
            self.rank_list.append(self.rank)
            self.out_list.append(str(data))
            self.rank += 1

        else:
            for number in data:
                self.rank_list.append(self.rank)
                self.out_list.append(str(number))
                self.rank += 1


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if data.__class__ == str:
            return True
        elif data.__class__ == list:
            for num in data:
                if num.__class__ != str:
                    return False
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if self.validate(data) is False:
            raise ValueError
        if data.__class__ != list:
            self.rank_list.append(self.rank)
            self.out_list.append(data)
            self.rank += 1

        else:
            for string in data:
                self.rank_list.append(self.rank)
                self.out_list.append(string)
                self.rank += 1


class LogProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if data.__class__ == dict:
            for key, value in data.items():
                if key.__class__ != str or value.__class__ != str:
                    return False
            return True
        elif data.__class__ == list:
            for entry in data:
                if entry.__class__ != dict:
                    return False
                for key, value in entry.items():
                    if key.__class__ != str or value.__class__ != str:
                        return False
            return True
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if self.validate(data) is False:
            raise ValueError
        if data.__class__ == dict:
            next_key = True
            for key, value in data.items():
                if next_key is True:
                    previous = key
                    next_key = False
                else:
                    self.rank_list.append(self.rank)
                    self.out_list.append(f"{data[previous]}: {data[key]}")
                    self.rank += 1
                    next_key = True

        elif data.__class__ == list:
            for elem in data:
                next_key = True
                for key, value in elem.items():
                    if next_key is True:
                        previous = key
                        next_key = False
                    else:
                        self.rank_list.append(self.rank)
                        self.out_list.append(f"{elem[previous]}: {elem[key]}")
                        self.rank += 1
                        next_key = True


def processing_data() -> None:
    i = 0
    num_data = NumericProcessor()
    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    print(" Trying to validate input \'42\':", num_data.validate(42))
    print(" Trying to validate input \'HELLO\':",
          num_data.validate("HELLO"))
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        num_data.ingest("foo")
    except ValueError:
        print(" Got exception: Improper numeric data")

    print(" Processing data: [1, 2, 3, 4, 5]")
    list_of_numbers = NumericProcessor()
    num_list: list[int] = [1, 2, 3, 4, 5]
    list_of_numbers.ingest(num_list)
    print(" Extracting 3 values...")
    while i < 3:
        rank, num = list_of_numbers.output()
        print(f" Numeric value {rank}: {num}")
        i += 1
    str_data = TextProcessor()
    print("\nTesting Text Processor...")
    print(" Trying to validate input \'42\':", str_data.validate(42))
    str_list = TextProcessor()
    print(" Processing data: ['Hello', 'Nexus', 'World']")
    word_list = ["Hello", "Nexus", "World"]
    str_list.ingest(word_list)
    i = 0
    print(" Extracting 2 values...")
    while i < 1:
        rank, str = str_list.output()
        print(f" Text value {rank}: {str}")
        i += 1
    logs_record = LogProcessor()
    logs = [
        {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
        {'log_level': 'ERROR', 'log_message': 'Unauthorized acccess!!'}]
    print("\nTesting Log Processor...")
    print(" Trying to validate input \'Hello\':",
          logs_record.validate("Hello"))
    print(" Processing data: ", logs)
    logs_record.ingest(logs)
    print(" Extracting 2 values...")
    i = 0
    while i < 2:
        rank, log = logs_record.output()
        print(f" Log Entry {rank}: {log}")
        i += 1


if __name__ == "__main__":
    processing_data()
