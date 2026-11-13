FROM node:24-slim
WORKDIR /app

# Copies the libraries we need 
COPY package.json package-lock.json ./

# pip install - reads libraries and installs 
RUN npm ci -omit=dev 

# copy all of the contents in the src folder to the src folder in image 
COPY src ./src

# OS variable -> where will the data be? THe service stores user passwords
ENV DATA_DIR=/app/data

# make directory on the image etc. 
RUN mkdir -p /app/data && chown node:node /app/data

# User
USER node

# getting the right port 
EXPOSE 3000

CMD ["node", "src/server.js"]