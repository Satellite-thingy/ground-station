import lzma

def CompressFile(file):
    compressedFile = lzma.compress(file)
    return compressedFile

def Compress(path, storage):
    file = storage.GetFile(path)
    compressedFile = CompressFile(file)
    newPath = storage.SaveFile(compressedFile)
    return newPath