# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    #use async to double a number, use a helper with asyncio.gather for each number, return the results in the original order
    async def double_number(n):
        return n * 2
    return await asyncio.gather(*(double_number(n) for n in numbers))


async def fastest(jobs):
    # Outline:
    #use an async helper that sleeps for a job's delay and returns its label. Start one helper task per job, then use as_completed to return the first result.
    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label
    tasks = [run_job(label, delay) for label, delay in jobs]
    for completed in asyncio.as_completed(tasks):
        return await completed
    return None


def echo_once(host, port, message):
    # Outline:
    #open a socket, connect to the server, send the encoded message, receive the reply, decode it, and close the socket.]
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((host, port))
        client.sendall(message.encode())
        reply = client.recv(1024)
        return reply.decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()
