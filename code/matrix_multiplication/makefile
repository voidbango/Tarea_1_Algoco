CXX = g++
CXXFLAGS = -O3 -Wall
TARGET = matrix_exec

all: compile

compile:
	$(CXX) $(CXXFLAGS) matrix_multiplication.cpp -o $(TARGET)

run:
	./$(TARGET)

clean:
	rm -f $(TARGET)