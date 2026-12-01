from abc import abstractmethod, ABC
import typing
from typing import Any, Protocol


class DataProcessor(ABC):
    def __init__(self):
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

    def ingest(self, data: Any) -> None:
        if self.validate(data) is False:
            raise ValueError
            return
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
            for key in data:
                if key.__class__ != dict:
                    return False
                for key, value in data:
                    if key.__class__ != str or value.__class__ != str:
                        return False
            return True
        return False

    def ingest(self, data: Any) -> None:
        if self.validate(data) is False:
            raise ValueError
            return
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

        else:
            for item in data:
                next_key = True
                for key, value in item.items():
                    if next_key is True:
                        previous = key
                        next_key = False
                    else:
                        self.rank_list.append(self.rank)
                        self.out_list.append(f"{item[previous]}: {item[key]}")
                        self.rank += 1
                        next_key = True


class DataStream:
    def __init__(self):
        self._proc = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._proc.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        if len(self._proc) == 0:
            print("No processor found, no data")
            return
        for element in stream:
            accepted = False
            for processor in self._proc:
                if processor.validate(element) is True:
                    processor.ingest(element)
                    accepted = True
                if accepted is False:
                    print("DataStream error - Can't process element"
                          " in stream: ", element)

    def print_processor_stats(self) -> None:
        print("== DataStream statistics ==")
        if len(self._proc) == 0:
            print("No processor found, no data")
            return
        else:
            for processor in self._proc:
                print(f"{processor.__class__.__name__}:"
                      f" total {processor.rank} items processed, remaining"
                      f" {len(processor.rank_list)} on processor")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proccess in self._proc:
            i = 0
            list_output: list[Any] = []
            while i < nb:
                if len(proccess.self.out_list) == 0:
                    return
                list_output.append(proccess.output())
                i += 1
            plugin.process_output(list_output)


class ExportPlugin(Protocol):

    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class ExportCVS(ExportPlugin):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        cvs_format = ""
        first = False
        for num, string in data:
            if first is False:
                cvs_format = cvs_format + string
                first = True
            else:
                cvs_format = f"{cvs_format}," + string
        print("CVS Output:")
        print(cvs_format)


class ExportJSON(ExportPlugin):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        json_prefix = "item_"
        json_format = [f"{json_prefix}{rank}: {item}" for rank, item in data]
        print("JSON Output:")
        print(json_format)


def processing_data():
    print("=== Code Nexus - Data Stream ===\n")
    print("Initialize Data Stream...")
    mediator = DataStream()
    mediator.print_processor_stats()
    print("\nRegistering Processors")
    num_proc = NumericProcessor()
    text_proc = TextProcessor()
    log_proc = LogProcessor()
    data_batch = [
        'Hello world', [3.14, -1, 2.71],
        [{
            'log_level': 'WARNING',
            'log_message': 'Telnet access! Use ssh instead'
            },
         {
            'log_level': 'INFO', 'log_message': 'User wil isconnected'
            }], 42, ['Hi', 'five']]
    print("\nSend first batch of data on stream: ", data_batch)
    mediator.register_processor(num_proc)
    mediator.register_processor(text_proc)
    mediator.register_processor(log_proc)
    mediator.process_stream(data_batch)
    mediator.print_processor_stats()
    print("\nSend 3 processed data from each processor to a CSV plugin:")
    cvs_output = ExportCVS()
    json_output = ExportJSON()
    mediator.output_pipeline(3, cvs_output)
    mediator.print_processor_stats()
    data2_batch = [
        21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
        [
            {'log_level': ' ERROR', 'log_message': '500 server crash'},
            {'log_level': 'NOTICE', 'log_message': 'Certificateexpires in '
                '10 days'}
        ],
        [32, 42, 64, 84, 128, 168], 'World hello'
             ]
    print("\nSend another batch of data: ", data2_batch)
    mediator.process_stream(data2_batch)
    mediator.print_processor_stats()
    print("\nSend 5 processed data from each processor to a JSON plugin:")
    mediator.output_pipeline(5, json_output)
    mediator.print_processor_stats()


if __name__ == "__main__":
    processing_data()
