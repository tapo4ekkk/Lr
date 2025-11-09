program ReverseNumbers;

const
  InputFileName = 'input.txt';  // Имя входного файла
  OutputFileName = 'output.txt';  // Имя выходного файла

var
  inputFile, outputFile: TextFile;
  numberList: array of Integer;  // Динамический массив для хранения чисел
  numCount, i: Integer;
  num: Integer;

begin
  // Открытие входного файла для чтения
  AssignFile(inputFile, InputFileName);
  Reset(inputFile);

  // Считываем все числа в массив
  numCount := 0;
  while not Eof(inputFile) do
  begin
    Read(inputFile, num);
    SetLength(numberList, numCount + 1);
    numberList[numCount] := num;
    Inc(numCount);
  end;

  // Закрытие входного файла
  CloseFile(inputFile);

  // Открытие выходного файла для записи
  AssignFile(outputFile, OutputFileName);
  Rewrite(outputFile);

  // Запись чисел в обратном порядке в выходной файл
  for i := numCount - 1 downto 0 do
  begin
    Write(outputFile, numberList[i], ' ');
  end;

  // Закрытие выходного файла
  CloseFile(outputFile);

  writeln('Числа успешно переписаны в файл в обратном порядке.');
end.
