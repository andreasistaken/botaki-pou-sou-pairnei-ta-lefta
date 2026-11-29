package main

import (
	"bytes"
	"encoding/json"
	"fmt"
	"log"
	"net/http"
)

type Project struct {
	Name        string `json:"name"`
	Deadline    string `json:"2-12-2025 12:00:00"`
	Description string `json:"description"`
	GithubRepo  string `json:"https://github.com/andreasistaken/botaki-sou-pairnei-ta-lefta"`
	Amount      string `json:"11"`
}

func main() {

	project := Project{
		Name:        "million dollar idea",
		Deadline:    "2-12-2025 12:00:00",
		Description: "very descriptive description",
		GithubRepo:  "https://github.com/andreasistaken/botaki-sou-pairnei-ta-lefta",
		Amount:      "12",
	}

	json, err := json.Marshal(project)
	if err != nil {
		log.Fatal(err)
	}

	req, err := http.NewRequest("POST", "http://localhost:3000/make-project", bytes.NewBuffer(json))
	if err != nil {
		log.Fatal(err)
	}

	req.Header.Set("Content-Type", "application/json")

	client := &http.Client{}
	resp, err := client.Do(req)
	if err != nil {
		log.Fatal(err)
	}
	defer resp.Body.Close()

	fmt.Println(resp)

}
